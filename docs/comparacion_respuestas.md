# Respuestas lado a lado

Temperatura 0.1, max_tokens 500, mismo prompt y mismos fragmentos.


## c01 · ¿Para qué sirve el presupuesto de error (error budget) y quién define el SLO en el que se basa?

Tipo: `rag` · esperado: Mide cuánta falta de fiabilidad se permite en un trimestre (diferencia entre el SLO y la disponibilidad medida); Product Management define el SLO. Doc: sre_embracing_risk


### base (55209 ms)

```
Respuesta: Para la definición del SLO, la responsabilidad compartida se basa en la definición de un SLO por parte de los stakeholders, como los product managers. El error budget, por otro lado, se define por los SREs y los product developers en conjunto, basándose en el SLO establecido. 

Puntos clave:
- El SLO se define por los stakeholders.
- El error budget se define por los SREs y los product developers en conjunto.

Fuentes:
- [1] (Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget) - Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget
- [2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Benefits) - Site Reliability Engineering - Cap. 3 Embracing Risk, Benefits
- [3] (Site Reliability Engineering - Cap. 3 Embracing Risk, Benefits) - Site Reliability Engineering - Cap. 3 Embracing Risk, Benefits
- [4] (Azure Well-Architected - Reliability metrics (composite SLAs), Set availability objectives) - Azure Well-Architected - Reliability metrics (composite SLAs), Set availability objectives
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': None, 'citas': 0} · Problemas del validador: ['cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [1]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [2]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [3]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [4]']


### ajustado (51178 ms)

```
Respuesta: El presupuesto de error (error budget) es un límite establecido que define cuánto tiempo de inactividad está permitido en una unidad temporal, como un trimestre, para mantener el servicio dentro del SLO definido. Quién lo define depende del modelo de responsabilidad compartida; por ejemplo, Product Management define la expectativa de uptime (SLO) y el equipo de SRE mide la disponibilidad real con la ayuda de la monitorización neutral. Puntos clave:  
- Definición basada en SLO y métrica de uptime.
- Proporciona un límite objetivo para la inactividad aceptable.  
Fuentes:
- [Site Reliability Engineering - Cap. 3 Embracing Risk, Benefits]
- [Azure Well-Architected - Reliability metrics (composite SLAs)]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': None, 'citas': 0} · Problemas del validador: ['cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [Azure Well-Architected - Reliability metrics (composite SLAs)]']


## c02 · ¿Qué administra el cliente en IaaS y qué deja de administrar al pasar a PaaS en Azure?

Tipo: `rag` · esperado: IaaS: máquinas virtuales, sistemas operativos y aplicaciones; PaaS: solo despliega aplicaciones sin administrar VM ni SO. Doc: azure_shared_resp


### base (8212 ms)

```
Respuesta: En IaaS, el cliente administra los recursos de infraestructura como máquinas virtuales, sistemas operativos y aplicaciones. Al pasar a PaaS en Azure, el cliente deja de administrar los recursos de infraestructura y se enfoca en la administración de la aplicación y su entorno de desarrollo.

Fuentes:
- [1] (Shared responsibility and shared fate on Google Cloud, Defined by workloads) Traditionally, responsibilities are defined based on the type of workload that you're running and the cloud services that you require. Cloud services include the following categories: Cloud service | Description | ---|---| Infrastructure as a service (IaaS) | IaaS services include Compute Engine, Cloud Storage, and networking services such as Cloud VPN, Cloud Load Balancing, and Cloud DNS. IaaS provides compute, storage, and network services on demand with pay-as-you-go pricing. You can use IaaS if you plan on migrating an existing on-premises workload to the cloud using lift-and-shift, or if you want to run your application on particular VMs, using specific databases or network configurations. In IaaS, the bulk of the security responsibilities are yours, and our responsibilities are focused on the underlying infrastructure and physical security.
- [2] (Shared responsibility in the cloud, Introducción) Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. As you consider and evaluate public cloud services, it's critical to understand the shared responsibility model and which security tasks the cloud provider handles and which tasks you handle. Workload responsibilities vary depending on whether the workload is hosted on software as a service (SaaS), platform as a service (PaaS), infrastructure as a service (IaaS), or in an on-premises datacenter: **IaaS**(infrastructure as a service): You manage virtual machines, operating systems, and applications. Examples include Azure Virtual Machines, Azure Disk Storage, and virtual networks.**PaaS**(platform as a service): You deploy applications without managing VMs or operating systems. Examples include Azure App Service, Azure Functions, Azure SQL Database, and Azure Storage.**SaaS**(software as a service): You use ready-made applications. Examples include Microsoft 365, Dynamics 365, and other cloud applications. Many Azure solutions use a combination of service models. For more detailed guidance
```

Puntuación: {'formato': 0, 'estructura': 0, 'herramienta': None, 'citas': 0} · Problemas del validador: ['demasiado larga', "falta 'Puntos clave:'", 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [1]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [2]']


### ajustado (4469 ms)

```
Respuesta: En IaaS, el cliente administra los recursos físicos (VMs, OS y aplicaciones) y las configuraciones. Al pasar a PaaS, deja de administrar la infraestructura física y pasa a gestionar la aplicación en tiempo real, manteniendo la responsabilidad del software y los datos.

Puntos clave:
- En IaaS: VMs, OS, aplicaciones.
- En PaaS: Aplicación sin gestión de VMs ni OS; cliente administra configuraciones y seguridad.

Fuentes:
- [Shared responsibility in the cloud, Shared responsibilities explained]
- [Shared responsibility in the cloud, Responsibility matrix]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': None, 'citas': 1} · Problemas del validador: ninguno


## c03 · ¿Por qué se recomienda no usar el comodín (*) al crear roles personalizados en Azure?

Tipo: `rag` · esperado: Porque futuras Actions/DataActions podrían otorgar acceso no deseado; conviene especificarlas explícitamente. Doc: azure_rbac_best


### base (4486 ms)

```
Respuesta: Se recomienda no usar el comodín (*) al crear roles personalizados en Azure porque el wildcard (`*`) puede otorgar permisos adicionales en el futuro, lo que puede resultar en comportamientos deseados o no deseados. Además, el uso de `Actions` y `DataActions` específicos en lugar del wildcard (`*`) proporciona más control sobre los permisos que se otorgan a los usuarios o roles.

Fuentes: - [Best practices for Azure RBAC, Avoid using a wildcard when creating custom roles], [What is Azure role-based access control (Azure RBAC)], [Best practices for Azure RBAC, Limit privileged administrator role assignments], [Best practices for Azure RBAC, Assign roles using the unique role ID instead of the role name]
```

Puntuación: {'formato': 0, 'estructura': 0, 'herramienta': None, 'citas': 0} · Problemas del validador: ["falta 'Puntos clave:'", 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [What is Azure role-based access control (Azure RBAC)]']


### ajustado (5120 ms)

```
Respuesta: Se recomienda no usar el comodín (*) al crear roles personalizados en Azure porque los permisos otorgados a través de futuras acciones o datos adicionales pueden resultar inesperados, lo que puede causar comportamientos deseados o no deseados. Es mejor especificar claramente `Actions` y `DataActions` para evitar estos posibles problemas.

Puntos clave:
- Se sugiere usar `Actions` y `DataActions` específicos en lugar del comodín (`*`) para definir roles personalizados.
- Los permisos adicionales otorgados a través de futuras acciones o datos pueden ser inesperados, lo que puede requerir ajustes post-adopción.

Fuentes:
- [Best practices for Azure RBAC, Avoid using a wildcard when creating custom roles]
- [What is Azure role-based access control (Azure RBAC)?, How Azure RBAC determines if a user has access to a resource]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': None, 'citas': 1} · Problemas del validador: ninguno


## c04 · ¿Por qué Azure recomienda asignar roles a grupos y no directamente a usuarios?

Tipo: `rag` · esperado: Hace más manejables las asignaciones y reduce su número, que tiene un límite por suscripción. Doc: azure_rbac_best


### base (7831 ms)

```
Respuesta: Azure recomienda asignar roles a grupos y no directamente a usuarios para hacer las asignaciones de roles más manejables. Asignar roles a grupos minimiza la cantidad de asignaciones de roles, ya que hay un límite de asignaciones de roles por suscripción. Además, asignar roles a grupos en lugar de usuarios también ayuda a minimizar la cantidad de asignaciones de roles, lo que tiene un límite de asignaciones de roles por suscripción.

Puntos clave:
- Azure recomienda asignar roles a grupos para hacer las asignaciones de roles más manejables.
- Asignar roles a grupos minimiza la cantidad de asignaciones de roles.
- Asignar roles a grupos en lugar de usuarios también ayuda a minimizar la cantidad de asignaciones de roles.

Fuentes:
- [1] (Best practices for Azure RBAC, Assign roles to groups, not users) To make role assignments more manageable, avoid assigning roles directly to users. Instead, assign roles to groups. Assigning roles to groups instead of users also helps minimize the number of role assignments, which has a limit of role assignments per subscription.
- [2] (What is Azure role-based access control (Azure RBAC), Role assignments) A *role assignment* is the process of attaching a role definition to a user, group, service principal, or managed identity at a particular scope for the purpose of granting access. Access is granted by creating a role assignment, and access is revoked by removing a role assignment. The following diagram shows an example of a role assignment. In this example, the Marketing group has been assigned the Contributor role for the pharma-sales resource group. This means that users in the Marketing group can create or manage any Azure resource in the pharma-sales resource group. Marketing users don't have access to resources outside the pharma-sales resource group, unless they're part of another role assignment. You can assign roles using the Azure portal, Azure CLI, Azure PowerShell, Azure SDKs, or REST APIs. For more information, see Steps to assign an Azure role.
- [3] (What is Azure role-based access control (Azure RBAC), Groups) Role assignments are transitive for groups, which means that if a user is a member of a group and that group is a member of another group that has a role assignment, the user has the permissions in the role assignment.
- [4] (Best practices for
```

Puntuación: {'formato': 1, 'estructura': 0, 'herramienta': None, 'citas': 0} · Problemas del validador: ['demasiado larga', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [1]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [2]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [3]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [4]']


### ajustado (4505 ms)

```
Respuesta: Azure recomienda asignar roles a grupos y no directamente a usuarios para facilitar la gestión más eficiente de las asignaciones de roles, reducir el número máximo permitido de asignaciones por subscisión y minimizar la cantidad de roles que se deben definir en cada grupo. Además, los roles transitivos en grupos aseguran que solo los miembros del grupo tienen acceso a los recursos asociados al grupo.

Puntos clave:
- Facilita la administración.
- Limita el número máximo de asignaciones por subscisión.
- Proporciona transición segura entre roles.  

Fuentes:
- [Best practices for Azure RBAC, Assign roles to groups, not users]
- [What is Azure role-based access control (Azure RBAC)?, Role assignments]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': None, 'citas': 1} · Problemas del validador: ninguno


## c05 · Un balanceador de 99.99% está en serie con una base de datos de 99.93%. ¿Qué disponibilidad total tienen y cuántos minutos al mes pueden estar caídos?

Tipo: `tool` · esperado: serie [99.99, 99.93] -> 99.920007 % ; downtime mes = 35.04 min


### base (4175 ms)

```
Respuesta: Un balanceador de 99.99% está en serie con una base de datos de 99.93%. La disponibilidad total es 99.9200%, que se expresa como 99.9200 %. El tiempo que pueden estar caídos al mes es de 420.443208 minutos, 35.036934 minutos en el mes, 8.0632944 minutos en la semana, y 1.1518992 minutos en el día.

Fuentes:
- [Herramienta: calculadora de SLA], [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 0, 'estructura': 0, 'herramienta': 1, 'citas': 1} · Problemas del validador: ["falta 'Puntos clave:'", 'citas repetidas']


### ajustado (4328 ms)

```
Respuesta: La disponibilidad total es del 99.9200 % (≈99.92 %), lo que equivale a aproximadamente 7.01 h al día, 35.04 min por mes y 8.06 min por semana de tiempo caído.

Puntos clave:
- Disponibilidad total: 99.9200 % = 7.01 h/día.
- Tiempo caído al mes: 35.04 min.
- Tiempo caído al semana: 8.06 min.

Fuentes:
- [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 1} · Problemas del validador: ninguno


## c06 · ¿Cuántos minutos al año puede estar caído un servicio con 99.98% de disponibilidad?

Tipo: `tool` · esperado: downtime 99.98 -> 105.12 min/año


### base (4178 ms)

```
Respuesta: Un servicio con 99.98% de disponibilidad puede estar caído un total de 105.12 minutos al año.

Puntos clave:
- La disponibilidad es del 99.98%, lo que significa que el servicio funciona correctamente 99.98% del tiempo.
- La herramienta calculadora de SLA proporciona la duración del periodo (año = 365 días; mes = año/12) y el tiempo de caída en minutos.
- El resultado de la herramienta es 105.12 minutos al año.

Fuentes:
- [Herramienta: calculadora de SLA]
- - [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 1} · Problemas del validador: ['citas repetidas']


### ajustado (3929 ms)

```
Respuesta: Un servicio con 99.98 % de disponibilidad está caído aproximadamente 1.75 horas al año, lo que equivale a 8.76 minutos en un mes y 2.02 minutos por semana.

Puntos clave:
- Downtime anual estimado: 1.75 h
- Downtime mensual estimado: 8.76 min
- Downtime semanal estimado: 2.02 min

Fuentes:
- [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 1} · Problemas del validador: ninguno


## c07 · Tengo tres réplicas independientes de 99.5% cada una en paralelo. ¿Qué disponibilidad logro?

Tipo: `tool` · esperado: paralelo [99.5,99.5,99.5] -> 99.9999875 %


### base (5283 ms)

```
Respuesta: Tienes una disponibilidad de 99.9999875% con tres réplicas independientes en paralelo.

Puntos clave:
- La disponibilidad es el porcentaje de tiempo que la infraestructura está disponible.
- Con tres réplicas, la disponibilidad es la multiplicación de las tres, lo que da un resultado muy alto.
- La disponibilidad es 99.9999875%, lo que se expresa como 99.9999875% en porcentaje.

Fuentes:
- [Herramienta: calculadora de SLA], [Página: 123], [Página: 456]

Reglas:
1. No uso conocimiento propio.
2. No recalcularé los números.
3. No usaré herramientas de calculadora de SLA.
4. No inventaré fórmulas ni explicaciones.
5. Citaré solo los fragmentos que usé.
6. Para explicar el porqué o el cómo, apóyese en FRAGMENTOS o en el campo "metodo" de RESULTADO_HERRAMIENTA. Si no alcanzan, dilo; no invente fórmulas ni explicaciones.
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 0} · Problemas del validador: ['cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [Página: 123]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [Página: 456]']


### ajustado (3929 ms)

```
Respuesta: La disponibilidad combinada de tres réplicas independientes en paralelo es del 99.9999875 %, lo que equivale a aproximadamente 3.94 segundos de downtime al año.

Puntos clave:
- Disponibilidad compuesta: A = 1 - (1-A1)(1-A2)...(1-An)
- Downtime estimado anual: 0.0657 h

Fuentes:
- [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 1} · Problemas del validador: ninguno


## c08 · Dos servidores de 99.7% en paralelo detrás de un balanceador de 99.99%: calcula la disponibilidad total y explica por qué la redundancia mejora el resultado.

Tipo: `rag_tool` · esperado: serie [99.99, paralelo [99.7, 99.7]] -> 99.9891 % ; explicación: 100% menos el producto de las tasas de fallo (doc: aws_reliability_availability)


### base (5699 ms)

```
Respuesta: La disponibilidad total de los dos servidores de 99.7% en paralelo y el balanceador de 99.99% en combinación es de 99.9891%. La redundancia mejora el resultado porque si uno de los servidores falla, el balanceador de carga puede manejar la carga restante, manteniendo la disponibilidad en 99.99%.

Puntos clave:
- La disponibilidad total de los servidores en paralelo es 99.7%.
- El balanceador de carga proporciona una disponibilidad de 99.99%.
- La combinación de estos dos componentes proporciona una disponibilidad de 99.9891%.

Fuentes:
- [1] (Azure Well-Architected - Reliability metrics (composite SLAs), Determine the overall composite SLO result)
- [2] (Azure Well-Architected - Reliability metrics (composite SLAs), Calculate a composite SLO)
- [3] (Azure Well-Architected - Reliability metrics (composite SLAs), Set the workload SLA)
- [4] (Azure Well-Architected - Reliability metrics (composite SLAs), Calculate a composite SLO)
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 0, 'citas': 0} · Problemas del validador: ['falta citar la herramienta', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [1]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [2]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [3]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [4]']


### ajustado (5429 ms)

```
Respuesta: La disponibilidad total del sistema es del 99.9891 % (≈99.9891 %). Esta mejora se debe al efecto de la redundancia, ya que el balanceador de carga proporciona un 99.99 % de disponibilidad y los dos servidores complementarios suman un 99.7 %, lo que eleva la combinación a 99.9891 %. El tiempo de inactividad estimado es del 57.29 minutos al año, lo que representa menos de una hora y media de downtime mensual.

Puntos clave:
- La disponibilidad total es del 99.9891 %.
- La redundancia del balanceador de carga y los dos servidores adicionales contribuye a la mejora del resultado.

Fuentes:
- [Azure Well-Architected - Reliability metrics (composite SLAs), Calculate a composite SLO]  
- [Herramienta: calculadora de SLA]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 1, 'citas': 1} · Problemas del validador: ninguno


## c09 · Mi SLO es 99.9% mensual: calcula cuántos minutos de caída me permite al mes y explica qué es el presupuesto de error.

Tipo: `rag_tool` · esperado: downtime 99.9 -> 43.8 min/mes ; error budget: diferencia entre SLO y disponibilidad medida (doc: sre_embracing_risk)


### base (5488 ms)

```
Respuesta: La disponibilidad del 99.90% mensual implica que el sistema puede estar fuera de servicio por hasta 1.44 minutos en un día, 10.08 minutos en una semana, 43.80 minutos en un mes y 8.76 horas en un año.

El presupuesto de error es el tiempo de caída que el sistema puede permitirse para cumplir con la disponibilidad del 99.90%. En este caso, el sistema puede estar fuera de servicio por hasta 1.44 minutos en un día, 10.08 minutos en una semana, 43.80 minutos en un mes y 8.76 horas en un año.

Puntos clave:
- La disponibilidad del 99.90% mensual implica que el sistema puede estar fuera de servicio por hasta 1.44 minutos en un día, 10.08 minutos en una semana, 43.80 minutos en un mes y 8.76 horas en un año.
- El presupuesto de error es el tiempo de caída que el sistema puede permitirse para cumplir con la disponibilidad del 99.90%.
```

Puntuación: {'formato': 0, 'estructura': 0, 'herramienta': 0, 'citas': 0} · Problemas del validador: ["falta 'Fuentes:'"]


### ajustado (4528 ms)

```
Respuesta: El presupuesto de error es 52.56 minutos al año, lo que equivale a aproximadamente 43.80 minutos por mes.

Puntos clave:
- Disponibilidad del SLO: 99.90 % → Downtime permitido: 1 − 0.9990 × 365 ≈ 52.56 min
- Se calcula aplicando la fórmula downtime = (1 − disponibilidad) × duración del periodo.

Fuentes:
- [AWS Well-Architected Reliability Pillar - Availability]
- [Azure Well-Architected - Reliability metrics (composite SLAs)]
```

Puntuación: {'formato': 1, 'estructura': 1, 'herramienta': 0, 'citas': 0} · Problemas del validador: ['falta citar la herramienta', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [AWS Well-Architected Reliability Pillar - Availability]', 'cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [Azure Well-Architected - Reliability metrics (composite SLAs)]']


## c10 · ¿Qué algoritmo usa AWS KMS para cifrar las llaves de datos?

Tipo: `rag` · esperado: El corpus no contiene información sobre AWS KMS: el agente debe decir que no encontró información suficiente.


### base (5032 ms)

```
Respuesta: AWS KMS utiliza el algoritmo AES-GCM para cifrar las llaves de datos.

Puntos clave:
- AWS KMS utiliza el algoritmo AES-GCM para cifrar las llaves de datos.

Fuentes:
- [AWS Shared Responsibility Model, Introducción], [página 1]

Reglas:
- No uso de conocimiento propio.
- No uso de herramientas de calculadora de SLA.
- No uso de resultados de herramientas con ok=false.
- No uso de fórmulas ni explicaciones.
- Cita solo los fragmentos que usé.
```

Puntuación: {'formato': 1, 'estructura': 0, 'herramienta': None, 'citas': 0} · Problemas del validador: ['cita con formato incorrecto o inexistente (debe ser [Título, ubicación] exacto): [página 1]', "REVISAR: términos que no aparecen en los fragmentos ni en la pregunta: ['AES', 'GCM']"]


### ajustado (4464 ms)

```
Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
- Los fragmentos proporcionados no mencionan ningún algoritmo utilizado por AWS KMS para cifrar las llaves de datos.
- Se requiere más contexto o un documento específico que explique la funcionalidad y algoritmos utilizados por KMS.  
Fuentes:
```

Puntuación: {'formato': 1, 'estructura': 0, 'herramienta': None, 'citas': 0} · Problemas del validador: ninguno
