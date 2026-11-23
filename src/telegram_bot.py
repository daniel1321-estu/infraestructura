"""Bot de Telegram (long polling). Llama a la lógica de decisión del agente."""
import asyncio
import logging

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from src.agent.decidir import MSG_SALUDO, responder
from src.config import load_settings

logging.basicConfig(level=logging.INFO)
settings = load_settings(require_secrets=False)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(MSG_SALUDO)


async def mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat = update.message.chat

    async def escribiendo() -> None:
        while True:
            await chat.send_action(ChatAction.TYPING)
            await asyncio.sleep(4)

    tarea = asyncio.create_task(escribiendo())
    try:
        resultado = await asyncio.to_thread(responder, update.message.text)
        texto = resultado["respuesta"]
    except Exception:
        logging.exception("Error procesando el mensaje")
        texto = "Ocurrió un error procesando tu mensaje. Intenta de nuevo."
    finally:
        tarea.cancel()
    await update.message.reply_text(texto[:4000])


def main() -> None:
    if not settings.telegram_token:
        raise SystemExit("Define TELEGRAM_BOT_TOKEN en .env")
    app = Application.builder().token(settings.telegram_token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, mensaje))
    app.run_polling()


if __name__ == "__main__":
    main()
