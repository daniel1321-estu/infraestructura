"""LÓGICA DE DECISIÓN del agente. Esta es la parte que se explica línea por línea.

Flujo:
  1. Reglas (reglas.py) intentan clasificar la pregunta.
  2. Si hace falta (reglas indecisas, o se necesitan parámetros / traducción), el analizador por API
     (analizador.py) responde en UNA llamada.
  3. Decisión final del tipo:  la regla manda; si no hubo regla, manda el modelo; si falla todo, 'rag'.
  4. Según el tipo, se ejecuta una rama:
        direct   -> respuesta fija, sin RAG ni modelo redactor
        rag      -> recuperar fragmentos -> redactar
        tool     -> ejecutar herramienta -> redactar
        rag_tool -> recuperar + ejecutar -> redactar
  5. Todo queda registrado en la traza (traces/trazas.jsonl).
"""
import re
import time

from src.agent.analizador import analizar
from src.agent.prompts import SYSTEM_PROMPT, construir_prompt_usuario
from src.agent.reglas import clasificar_por_reglas
from src.config import Settings, load_settings
from src.llm.client import LLMError, chat
from src.tools.sla import ejecutar_herramienta
from src.tracing import log_trace

MSG_SALUDO = ("Hola. Soy el asistente de Infraestructura de TI. Puedo explicarte el modelo de responsabilidad "
              "compartida, el SLA compuesto y la disponibilidad, e IAM con el principio de menor privilegio, "
              "y calcular SLA en serie/paralelo. ¿Qué quieres saber?")
MSG_FUERA = ("Solo puedo ayudar con: modelo de responsabilidad compartida, SLA compuesto y disponibilidad, "
             "e IAM y menor privilegio. ¿Quieres preguntarme algo de esos temas?")
MSG_SIN_CORPUS = "No encontré información suficiente sobre eso en el corpus de documentos."
MSG_FALTAN_DATOS = ("Para calcularlo necesito los porcentajes de disponibilidad de cada componente y cómo se "
                    "conectan (en serie o en paralelo). Ejemplo: «3 servicios de 99.9% en serie».")
MSG_ERROR_MODELO = "No pude generar la respuesta en este momento. Intenta de nuevo en un minuto."


def buscar(consulta: str, k: int) -> list[dict]:
    from src.rag.retrieve import retrieve      # import diferido: así las pruebas no necesitan Chroma
    return retrieve(consulta, k)


def redactar(pregunta: str, tipo: str, fragmentos, resultado_herramienta, s: Settings) -> tuple[str, str]:
    mensajes = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": construir_prompt_usuario(pregunta, tipo, fragmentos, resultado_herramienta)}]
    if s.redactor_backend == "llm":
        modelo = s.llm_model
        texto = chat(s.llm_base_url, s.llm_api_key, modelo, mensajes, temperature=0.2, max_tokens=500, timeout=300)
    else:
        modelo = s.classifier_model
        extra = {"reasoning_effort": s.classifier_reasoning_effort} if s.classifier_reasoning_effort else None
        texto = chat(s.classifier_base_url, s.classifier_api_key, modelo, mensajes,
                     temperature=0.2, max_tokens=1200, extra=extra)
    return texto, modelo


def tiene_cita(respuesta: str) -> bool:
    return bool(re.search(r"fuentes?\s*:", respuesta, re.I)) and "[" in respuesta


def responder(pregunta: str, s: Settings | None = None) -> dict:
    s = s or load_settings(require_secrets=False)
    t0 = time.time()
    pregunta = (pregunta or "").strip()
    traza: dict = {"pregunta": pregunta}

    if not pregunta:
        return {"respuesta": MSG_FUERA, "tipo": "direct", "fuente_decision": "entrada_vacia"}
    pregunta = pregunta[:1500]

    # --- 1) Reglas -------------------------------------------------------------------------
    regla = clasificar_por_reglas(pregunta)
    traza["tipo_regla"] = regla.tipo if regla else None
    traza["motivo_regla"] = regla.motivo if regla else "R4_sin_regla"

    # --- 2) ¿Hace falta el analizador por API? ------------------------------------------------
    necesita_api = (regla is None
                    or regla.tipo in ("tool", "rag_tool")
                    or (regla.tipo == "rag" and s.query_translation))
    analisis, estado = (None, "no_necesario")
    if necesita_api:
        analisis, estado = analizar(pregunta, regla.tipo if regla else None, s)
    traza["analizador"] = estado
    traza["tipo_llm"] = analisis["tipo"] if analisis else None

    # --- 3) Decisión final del tipo -------------------------------------------------------------
    if regla is not None:
        tipo, fuente = regla.tipo, "regla"
    elif analisis is not None:
        tipo, fuente = analisis["tipo"], "llm"
    else:
        tipo, fuente = "rag", "respaldo"
    traza["tipo_final"], traza["fuente_decision"] = tipo, fuente

    consulta = (analisis or {}).get("consulta_en") or pregunta
    fragmentos, resultado_tool, texto, modelo = None, None, None, None

    try:
        # --- 4) Ramas -----------------------------------------------------------------------------
        if tipo == "direct":
            texto = MSG_SALUDO if (regla and regla.subtipo == "saludo") else MSG_FUERA

        else:
            if tipo in ("tool", "rag_tool"):
                args = (analisis or {}).get("herramienta")
                traza["herramienta_args"] = args
                if args is None:
                    resultado_tool = {"ok": False, "error": "No se pudieron identificar los datos del cálculo."}
                else:
                    resultado_tool = ejecutar_herramienta(args)
                traza["herramienta_ok"] = resultado_tool["ok"]
                if tipo == "tool" and not resultado_tool["ok"]:
                    texto = f"{MSG_FALTAN_DATOS}\n(Detalle: {resultado_tool['error']})"

            if tipo in ("rag", "rag_tool") and texto is None:
                traza["consulta_busqueda"] = consulta
                encontrados = buscar(consulta, s.rag_k)
                fragmentos = [f for f in encontrados if f["relevante"]]
                traza["fragmentos"] = [{"doc_id": f["doc_id"], "ubicacion": f["ubicacion"],
                                        "distancia": f["distancia"], "relevante": f["relevante"]}
                                       for f in encontrados]
                if not fragmentos and tipo == "rag":
                    texto = MSG_SIN_CORPUS

            if texto is None:
                texto, modelo = redactar(pregunta, tipo, fragmentos, resultado_tool, s)
    except LLMError as e:
        traza["error"] = str(e)
        texto = MSG_ERROR_MODELO
    except Exception as e:                      # nunca tumbar el bot por un fallo interno
        traza["error"] = f"{type(e).__name__}: {e}"
        texto = MSG_ERROR_MODELO

    traza.update(modelo_redactor=modelo, respuesta=texto, cita_ok=tiene_cita(texto),
                 latencia_ms=int((time.time() - t0) * 1000))
    log_trace(s.traces_path, **traza)
    return {"respuesta": texto, "tipo": tipo, "fuente_decision": fuente, "traza": traza}
