# Muestra de auditoría (25 de 142 aceptados)

Marca cada ejemplo: [x] correcto, o anota el problema. Resultado final: 16 / 25 sin defectos, 3 / 25 correctos con reserva, 6 / 25 con defectos (revisado el 30/11/2026 comparando cada respuesta con su resultado de herramienta y sus fragmentos).

## tr-095 · tool · calculo_combinado_tool

- [ ] CON DEFECTO: el texto dice que las pasarelas están «en serie» pero son redundantes (paralelo); el número es correcto

**Pregunta:** Un servidor web de 98.5% alimenta a dos pasarela de pagos redundantes de 99.5% y 99.2%. ¿Qué disponibilidad extremo a extremo tiene la cadena?

**Respuesta del dataset:**

Respuesta: La disponibilidad extremo a extremo de la cadena es del 98.496 %, lo que equivale a aproximadamente 5.49 días de inactividad al año.  
Puntos clave:
- Se calculó multiplicando la disponibilidad del servidor web (98.5 %) por la de ambas pasarelas en serie.  
- El tiempo de inactividad estimado es de 21.66 min al día, 10.98 h al mes, 2.53 h a la semana y 5.49 días al año.  
Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Un servidor web de 98.5% alimenta a dos pasarela de pagos redundantes de 99.5% y 99.2%. ¿Qué disponibilidad extremo a extremo tiene la cadena?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 98.49606, "disponibilidad_texto": "98.496 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 7904.70864, "mes": 658.72572, "semana": 151.597152, "dia": 21.656736}, "downtime_legible": {"anio": "5.49 días", "mes": "10.98 h", "semana": "2.53 h", "dia": "21.66 min"}}
```
</details>

---

## tr-048 · rag · definicion_menor_privilegio

- [x] correcto

**Pregunta:** ¿Por qué evitar asignar roles amplios en alcances amplios?

**Respuesta del dataset:**

Respuesta: Evitar asignar roles amplios en alcances amplios reduce la superficie de ataque, ya que limita los recursos que pueden ser comprometidos si el principal de seguridad es vulnerado, y sigue el principio de menor privilegio al conceder solo lo necesario para el trabajo.  
Puntos clave:
- Limita los recursos en riesgo al restringir roles y alcances.  
- Cumple con la práctica de otorgar el menor privilegio necesario.  
Fuentes:
- [Best practices for Azure RBAC, Only grant the access users need]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Por qué evitar asignar roles amplios en alcances amplios?
TIPO: rag
FRAGMENTOS:
[1] (Best practices for Azure RBAC, Only grant the access users need) Using Azure RBAC, you can segregate duties within your team and grant only the amount of access to users that they need to perform their jobs. Instead of giving everybody unrestricted permissions in your Azure subscription or resources, you can allow only certain actions at a particular scope. When planning your access control strategy, it's a best practice to grant users the least privilege to get their work done. Avoid assigning broader roles at broader scopes even if it initially seems more convenient to do so. When creating custom roles, only include the permissions users need. By limiting roles and scopes, you limit what resources are at risk if the security principal is ever compromised. The following diagram shows a suggested pattern for using Azure RBAC. For information about how to assign roles, see Assign Azure roles using the Azure portal.
[2] (Best practices for Azure RBAC, Limit privileged administrator role assignments) Some roles are identified as privileged administrator roles. Consider taking the following actions to improve your security posture: - Remove unnecessary privileged role assignments. - Avoid assigning a privileged administrator role when a job function role can be used instead. - If you must assign a privileged administrator role, use a narrow scope, such as resource group or resource, instead of a broader scope, such as management group or subscription. - If you are assigning a role with permission to create role assignments, consider adding a condition to constrain the role assignment. For more information, see Delegate Azure role assignment management to others with conditions. For more information, see List or manage privileged administrator role assignments.
[3] (Best practices for Azure RBAC, Assign roles to groups, not users) To make role assignments more manageable, avoid assigning roles directly to users. Instead, assign roles to groups. Assigning roles to groups instead of users also helps minimize the number of role assignments, which has a limit of role assignments per subscription.
[4] (Security best practices in IAM, Apply least-privilege permissions) When you set permissions with IAM policies, grant only the permissions required to perform a task. You do this by defining the actions that can be taken on specific resources under specific conditions, also known as *least-privilege permissions*. You might start with broad permissions while you explore the permissions that are required for your workload or use case. As your use case matures, you can work to reduce the permissions that you grant to work toward least privilege. For more information about using IAM to apply permissions, see Policies and permissions in AWS Identity and Access Management.
```
</details>

---

## tr-117 · rag_tool · calculo_y_concepto

- [x] correcto

**Pregunta:** Calcula la disponibilidad de nodos independientes en paralelo con 99.7%, 99.95% y 98.5%; además, aclárame qué es un SLI.

**Respuesta del dataset:**

Respuesta: La disponibilidad combinada de tres nodos independientes en paralelo con tasas de disponibilidad de 99.7 %, 99.95 % y 98.5 % es 99.99999775 %, según el cálculo de disponibilidad compuesto para configuración paralela. Un SLI (Service Level Indicator) es una medida cuantitativa cuidadosamente definida que refleja un aspecto del nivel de servicio, como latencia, tasa de error o disponibilidad.  

Puntos clave:
- Disponibilidad paralela = 1 − (1‑A₁)(1‑A₂)(1‑A₃), donde basta que uno funcione.  
- Un SLI cuantifica directamente una característica del servicio que importa a los usuarios, por ejemplo la disponibilidad o la latencia.  

Fuentes:
- [Site Reliability Engineering - Cap. 4 Service Level Objectives, Indicators]  
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Calcula la disponibilidad de nodos independientes en paralelo con 99.7%, 99.95% y 98.5%; además, aclárame qué es un SLI.
TIPO: rag_tool
FRAGMENTOS:
[1] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. **Applies to this Azure Well-Architected Framework Reliability checklist recommendation:** RE:04 | Define reliability and recovery targets for your workload. Use the targets to inform your design and as the foundation of your health model. | ---| This guide describes the recommendations for defining availability and recovery target metrics for critical workloads and flows. You should derive reliability targets from workshop exercises with business stakeholders. Then refine those targets by monitoring and testing your workloads. Set realistic expectations with your internal stakeholders about workload reliability. Then they can use contractual agreements to communicate those expectations to customers. Realistic expectations also help stakeholders understand and support your architectural design decisions and know that you're designing to optimally meet the targets that you agree on. Consider using the following metrics to quantify your business requirements. Term | Definition | ---|---| Service-level objective 
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget) In order to base these decisions on objective data, the two teams jointly define a quarterly error budget based on the service’s service level objective, or SLO (see Service Level Objectives). The error budget provides a clear, objective metric that determines how unreliable the service is allowed to be within a single quarter. This metric removes the politics from negotiations between the SREs and the product developers when deciding how much risk to allow. Our practice is then as follows: - Product Management defines an SLO, which sets an expectation of how much uptime the service should have per quarter. - The actual uptime is measured by a neutral third party: our monitoring system. - The difference between these two numbers is the "budget" of how much "unreliability" is remaining for the quarter. - As long as the uptime measured is above the SLO—in other words, as long as there is error budget remaining—new releases can be pushed. For example, imagine that a service’s SLO is to successfully serve 99.999% of all queries per quarter. This means that the service’s error budget is a failure rate of 0.001% for a given quarter. If a problem causes us to fail 0.0002% of the expected 
[3] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Service Level Objectives) It’s impossible to manage a service correctly, let alone well, without understanding which behaviors really matter for that service and how to measure and evaluate those behaviors. To this end, we would like to define and deliver a given *level of service* to our users, whether they use an internal API or a public product. We use intuition, experience, and an understanding of what users want to define *service level indicators* (SLIs), *objectives* (SLOs), and *agreements* (SLAs). These measurements describe basic properties of metrics that matter, what values we want those metrics to have, and how we’ll react if we can’t provide the expected service. Ultimately, choosing appropriate metrics helps to drive the right action if something goes wrong, and also gives an SRE team confidence that a service is healthy. This chapter describes the framework we use to wrestle with the problems of metric modeling, metric selection, and metric analysis. Much of this explanation would be quite abstract without an example, so we’ll use the Shakespeare service outlined in Shakespeare: A Sample Service to illustrate our main points.
[4] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Indicators) An SLI is a service level *indicator*—a carefully defined quantitative measure of some aspect of the level of service that is provided. Most services consider *request latency*—how long it takes to return a response to a request—as a key SLI. Other common SLIs include the *error rate*, often expressed as a fraction of all requests received, and *system throughput*, typically measured in requests per second. The measurements are often aggregated: i.e., raw data is collected over a measurement window and then turned into a rate, average, or percentile. Ideally, the SLI directly measures a service level of interest, but sometimes only a proxy is available because the desired measure may be hard to obtain or interpret. For example, client-side latency is often the more user-relevant metric, but it might only be possible to measure latency at the server. Another kind of SLI important to SREs is *availability*, or the fraction of the time that a service is usable. It is often defined in terms of the fraction of well-formed requests that succeed, sometimes called *yield*. (*Durability*—the likelihood that data will be retained over a long period of time—is equally important for data stora
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 99.99999775, "disponibilidad_texto": "99.99999775 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 0.011826, "mes": 0.0009855, "semana": 0.0002268, "dia": 3.24e-05}, "downtime_legible": {"anio": "709.56 ms", "mes": "59.13 ms", "semana": "13.61 ms", "dia": "1.94 ms"}}
```
</details>

---

## tr-014 · rag · reparto_iaas_paas_saas_nist

- [x] correcto con reserva: respuesta fiel a los fragmentos, pero la definición sí está en el corpus (fallo de recuperación)

**Pregunta:** ¿Qué es PaaS según NIST?

**Respuesta del dataset:**

Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
- No se menciona la definición de PaaS en los fragmentos proporcionados.  
- Falta el contenido necesario para responder la pregunta.  
Fuentes:

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Qué es PaaS según NIST?
TIPO: rag
FRAGMENTOS:
[1] (The NIST Definition of Cloud Computing (SP 800-145), p. 2) NIST Special Publication 800-145 The NIST Definition of Cloud Computing Peter Mell Timothy Grance C O M P U T E R S E C U R I T Y Computer Security Division Information Technology Laboratory National Institute of Standards and Technology Gaithersburg, MD 20899-8930 September 2011 U.S. Department of Commerce Rebecca M. Blank, Acting Secretary National Institute of Standards and Technology Patrick D. Gallagher, Under Secretary for Standards and Technology and Director
[2] (The NIST Definition of Cloud Computing (SP 800-145), p. 5) 1 1. Introduction 1.1 Authority The National Institute of Standards and Technology (NIST) developed this document in furtherance of its statutory responsibilities under the Federal Information Security Management Act (FISMA) of 2002, Public Law 107-347. NIST is responsible for developing standards and guidelines, including minimum requirements, for providing adequate information security for all agency operations and assets; but such standards and guidelines shall not apply to national security systems. This guideline is consistent with the requirements of the Office of Management and Budget (OMB) Circular A-130, Section 8b(3), “Securing Agency Information Systems,” as analyzed in A-130, Appendix IV: Analysis of Key Sections. Supplemental information is provided in A-130, Appendix III. This guideline has been prepared for use by Federal agencies. It may be used by nongovernmental organizations on a voluntary basis and is not subject to copyright, though attribution is desired. Nothing in this document should be taken to contradict standards and guidelines made mandatory and binding on Federal agencies by the Secretary of Commerce under statutory authority, nor should these guidelin
[3] (The NIST Definition of Cloud Computing (SP 800-145), p. 1) The NIST Definition of Cloud Computing Recommendations of the National Institute of Standards and Technology Peter Mell Timothy Grance Special Publication 800-145
[4] (The NIST Definition of Cloud Computing (SP 800-145), p. 4) iii Acknowledgements The authors Peter Mell and Timothy Grance of the National Institute of Standards and Technology (NIST) would like to thank the many experts in industry and government who contributed their thoughts to the creation and review of this definition. We especially acknowledge Murugiah Souppaya and Lee Badger, also of NIST, and Wayne Jansen of Booz Allen Hamilton, whose advice and technical insight assisted this effort. Errata The following changes have been incorporated into Special Publication 800-145, as of the date indicated in the table. DATE TYPE CHANGE PAGE NUMBER 4/27/2012 Editorial Corrected page number from “2” to “1” 1
```
</details>

---

## tr-022 · rag · siempre_del_cliente_datos_e_identidades

- [x] correcto

**Pregunta:** ¿Quién debe proteger los dispositivos que acceden a los servicios en la nube?

**Respuesta del dataset:**

Respuesta: La protección de los dispositivos que acceden a los servicios en la nube es responsabilidad del cliente, es decir, de la organización que utiliza los servicios.  
Puntos clave:
- El cliente debe proteger los dispositivos finales (móviles, laptops, desktops) que se conectan a la nube.  
- Esta responsabilidad se mantiene independientemente del tipo de despliegue.  
Fuentes:
- [Shared responsibility in the cloud, Responsibilities you always retain]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Quién debe proteger los dispositivos que acceden a los servicios en la nube?
TIPO: rag
FRAGMENTOS:
[1] (Shared responsibility in the cloud, Responsibilities you always retain) Regardless of the type of deployment, you always retain the following responsibilities: **Data**- You're responsible for your data, including data classification, data protection, encryption decisions, and compliance with data governance requirements.**Endpoints**- You're responsible for protecting client devices and endpoints that access your cloud services, including mobile devices, laptops, and desktops.**Accounts**- You're responsible for managing user accounts, including creating, managing, and removing user access.**Access management**- You're responsible for implementing and managing access controls, including role-based access control (RBAC), multifactor authentication, and conditional access policies.
[2] (AWS Shared Responsibility Model, Introducción) Shared Responsibility Model - Amazon Web Services (AWS) Skip to main content AWS Cloud Security Security Services Use Cases Compliance Data Protection Blog Partners Resources
[3] (Shared responsibility and shared fate on Google Cloud, Defined by workloads) In SaaS, we own the bulk of the security responsibilities. You remain responsible for your access controls and the data that you choose to store in the application. | Function as a service (FaaS) or serverless | FaaS provides the platform for developers to run small, single-purpose code (called FaaS has a similar shared responsibility list as SaaS. Cloud Run functions is a FaaS application. | The following diagram shows the cloud services and defines how responsibilities are shared between the cloud provider and customer. As the diagram shows, the cloud provider always remains responsible for the underlying network and infrastructure, and customers always remain responsible for their access policies and data.
[4] (Shared responsibility and shared fate on Google Cloud, Defined by location) Depending on your business scenario, you might need to consider your responsibilities based on the location of your business offices, your customers, and your data. Different countries and regions have created regulations that inform how you can process and store your customer's data. For example, if your business has customers who reside in the European Union, your business might need to abide by the requirements that are described in the General Data Protection Regulation (GDPR), and you might be obligated to keep your customer data in the EU itself. In this circumstance, you are responsible for ensuring that the data that you collect remains in the Google Cloud regions in the EU. For more information about how we meet our GDPR obligations, see GDPR and Google Cloud. For information about the requirements related to your region, see Compliance offerings. If your scenario is particularly complicated, we recommend speaking with our sales team or one of our partners to help you evaluate your security responsibilities.
```
</details>

---

## tr-030 · rag · definicion_disponibilidad_y_nueves_tabla

- [x] correcto

**Pregunta:** ¿Sobre qué periodos suele calcularse el porcentaje de disponibilidad?

**Respuesta del dataset:**

Respuesta: El porcentaje de disponibilidad se calcula sobre intervalos de tiempo definidos, típicamente un mes o un año, aunque también puede considerarse un período de tres años consecutivos.  
Puntos clave:
- Se mide como el porcentaje de tiempo que la carga de trabajo está disponible.
- Los períodos habituales son mensuales o anuales (y a veces un tramo de tres años).  
Fuentes:
- [AWS Well-Architected Reliability Pillar - Availability, Availability]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Sobre qué periodos suele calcularse el porcentaje de disponibilidad?
TIPO: rag
FRAGMENTOS:
[1] (AWS Well-Architected Reliability Pillar - Availability, Availability) *Availability* (also known as *service availability*) is both a commonly used metric to quantitatively measure resiliency, as well as a target resiliency objective. - **Availability**is the percentage of time that a workload is available for use. *Available for use* means that it performs its agreed function successfully when required. This percentage is calculated over a period of time, such as a month, year, or trailing three years. Applying the strictest possible interpretation, availability is reduced anytime that the application isn’t operating normally, including both scheduled and unscheduled interruptions. We define *availability* as follows: - Availability is a percentage uptime (such as 99.9%) over a period of time (commonly a month or year) - Common short-hand refers only to the “number of nines”; for example, “five nines” translates to being 99.999% available - Some customers choose to exclude scheduled service downtime (for example, planned maintenance) from the *Total Time*in the formula. However, this is not advised, as your users will likely want to use your service during these times. Here is a table of common application availability design goals and the maximum l
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Time-based availability) Using this formula over the period of a year, we can calculate the acceptable number of minutes of downtime to reach a given number of nines of availability. For example, a system with an availability target of 99.99% can be down for up to 52.56 minutes in a year and stay within its availability target; see Availability Table for a table. At Google, however, a time-based metric for availability is usually not meaningful because we are looking across globally distributed services. Our approach to fault isolation makes it very likely that we are serving at least a subset of traffic for a given service somewhere in the world at any given time (i.e., we are at least partially "up" at all times). Therefore, instead of using metrics around uptime, we define availability in terms of the *request success rate*. Aggregate availability shows how this yield-based metric is calculated over a rolling window (i.e., proportion of successful requests over a one-day window).
[3] (AWS Well-Architected Reliability Pillar - Availability, Availability) For your service it may be easier to count successful and failed requests instead of “time available for use”. In this case the following calculation can be used: This is often measured for one-minute or five-minute periods. Then a monthly uptime percentage (time-base availability measurement) can be calculated from the average of these periods. If no requests are received in a given period it is counted at 100% available for that time. **Calculating availability with hard dependencies.** Many systems have hard dependencies on other systems, where an interruption in a dependent system directly translates to an interruption of the invoking system. This is opposed to a soft dependency, where a failure of the dependent system is compensated for in the application. Where such hard dependencies occur, the invoking system’s availability is the product of the dependent systems’ availabilities. For example, if you have a system designed for 99.99% availability that has a hard dependency on two other independent systems that each are designed for 99.99% availability, the workload can theoretically achieve 99.97% availability: Availinvok × Avail dep1 × Avail = Avail *dep2*workload 99.99% × 9
[4] (Azure Well-Architected - Reliability metrics (composite SLAs), Calculate a composite SLO) the SLO for individual factors like code defects, scaling problems, and other code-related considerations. A composite SLO based on code and data availability: 99.86% per month. **Resource and application configuration SLO:**The team recognizes that cloud resources and application code must be properly configured. This target includes setting up autoscaling rules, deploying NSG rules, and selecting the correct size of SKUs. To account for configuration errors, they budget 10 minutes of monthly downtime, which is about 99.98% availability.A composite SLO based on configuration availability: 99.95% per month. **Operations SLO:**The workload team develops good DevOps culture by following Well-Architected Framework principles for Operational Excellence. They deploy cloud resources, configuration, and code every sprint.The team considers deployments to be a risk because they can destabilize a running system. There might be errors as a result of TLS certificate updates, DNS changes, or tool errors. The team also considers potential downtime caused by emergency fixes. They budget a total of 20 minutes of monthly downtime, which is approximately 99.95% availability. Maintenance windows are
```
</details>

---

## tr-106 · tool · calculo_downtime_tool

- [x] correcto

**Pregunta:** Registré 2 minutos de indisponibilidad durante un año. ¿A qué porcentaje de disponibilidad corresponde?

**Respuesta del dataset:**

Respuesta: La disponibilidad correspondiente a 2 minutos de indisponibilidad en un año es del 99.999619 %.
Puntos clave:
- Se calcula como 1 menos la razón entre minutos de caída y minutos del periodo.
- El resultado es 99.999619 % de disponibilidad.
Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Registré 2 minutos de indisponibilidad durante un año. ¿A qué porcentaje de disponibilidad corresponde?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "inversa", "disponibilidad_pct": 99.9996194824962, "disponibilidad_texto": "99.999619 %", "metodo": "disponibilidad = 1 - minutos_de_caida / minutos_del_periodo"}
```
</details>

---

## tr-016 · rag · reparto_iaas_paas_saas_nist

- [x] correcto

**Pregunta:** En SaaS, ¿qué controla el consumidor según NIST?

**Respuesta del dataset:**

Respuesta: En SaaS, el consumidor no gestiona ni controla la infraestructura subyacente (red, servidores, sistemas operativos, almacenamiento) ni las capacidades individuales de la aplicación, salvo posiblemente configuraciones limitadas específicas del usuario.  
Puntos clave:
- No controla la infraestructura subyacente ni los sistemas operativos.
- Sólo puede usar la aplicación del proveedor y ajustar configuraciones específicas de usuario.  
Fuentes:
- [The NIST Definition of Cloud Computing (SP 800-145), p. 6]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: En SaaS, ¿qué controla el consumidor según NIST?
TIPO: rag
FRAGMENTOS:
[1] (The NIST Definition of Cloud Computing (SP 800-145), p. 7) 3 languages, libraries, services, and tools supported by the provider.3 The consumer does not manage or control the underlying cloud infrastructure including network, servers, operating systems, or storage, but has control over the deployed applications and possibly configuration settings for the application-hosting environment. Infrastructure as a Service (IaaS). The capability provided to the consumer is to provision processing, storage, networks, and other fundamental computing resources where the consumer is able to deploy and run arbitrary software, which can include operating systems and applications. The consumer does not manage or control the underlying cloud infrastructure but has control over operating systems, storage, and deployed applications; and possibly limited control of select networking components (e.g., host firewalls). Deployment Models: Private cloud. The cloud infrastructure is provisioned for exclusive use by a single organization comprising multiple consumers (e.g., business units). It may be owned, managed, and operated by the organization, a third party, or some combination of them, and it may exist on or off premises. Community cloud. The cloud infrastru
[2] (The NIST Definition of Cloud Computing (SP 800-145), p. 6) the provider and consumer of the utilized service. Service Models: Software as a Service (SaaS). The capability provided to the consumer is to use the provider’s applications running on a cloud infrastructure2. The applications are accessible from various client devices through either a thin client interface, such as a web browser (e.g., web-based email), or a program interface. The consumer does not manage or control the underlying cloud infrastructure including network, servers, operating systems, storage, or even individual application capabilities, with the possible exception of limited user- specific application configuration settings. Platform as a Service (PaaS). The capability provided to the consumer is to deploy onto the cloud infrastructure consumer-created or acquired applications created using programming 1 Typically this is done on a pay-per-use or charge-per-use basis. 2 A cloud infrastructure is the collection of hardware and software that enables the five essential characteristics of cloud computing. The cloud infrastructure can be viewed as containing both a physical layer and an abstraction layer. The physical layer consists of the hardware resources that are nec
[3] (Shared responsibility and shared fate on Google Cloud, Defined by workloads) Traditionally, responsibilities are defined based on the type of workload that you're running and the cloud services that you require. Cloud services include the following categories: Cloud service | Description | ---|---| Infrastructure as a service (IaaS) | IaaS services include Compute Engine, Cloud Storage, and networking services such as Cloud VPN, Cloud Load Balancing, and Cloud DNS. IaaS provides compute, storage, and network services on demand with pay-as-you-go pricing. You can use IaaS if you plan on migrating an existing on-premises workload to the cloud using lift-and-shift, or if you want to run your application on particular VMs, using specific databases or network configurations. In IaaS, the bulk of the security responsibilities are yours, and our responsibilities are focused on the underlying infrastructure and physical security. | Platform as a service (PaaS) | PaaS services include App Engine, Google Kubernetes Engine (GKE), and BigQuery. PaaS provides the runtime environment that you can develop and run your applications in. You can use PaaS if you're building an application (such as a website), and want to focus on development not on the underlying infrastructu
[4] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Objectives) desired performance, which may be unrelated to the beliefs held by the people designing and operating the service. This dynamic can lead to both over-reliance on the service, when users incorrectly believe that a service will be more available than it actually is (as happened with Chubby: see The Global Chubby Planned Outage), and under-reliance, when prospective users believe a system is flakier and less reliable than it actually is.
```
</details>

---

## tr-151 · rag · sin_informacion

- [x] correcto

**Pregunta:** ¿Qué es un firewall de aplicaciones web?

**Respuesta del dataset:**

Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
- No se describe qué es un firewall de aplicaciones web en los fragmentos proporcionados.  
- Falta información específica sobre su función o características.  
Fuentes:

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Qué es un firewall de aplicaciones web?
TIPO: rag
FRAGMENTOS:
[1] (Azure Well-Architected - Reliability metrics (composite SLAs), Components) Here are some components that illustrate the concept of SLO definition. There are components in this architecture that aren't included in the following list. For example, even though Key Vault is part of the critical request flow, it isn't part of the response use case. If Key Vault is unavailable, the application continues to function by using secrets that are loaded during startup. However, if the application needs to scale, Key Vault availability becomes critical because new nodes need to be loaded with secrets. In this example, scaling operations aren't considered. Other components are omitted for brevity. **Azure Front Door**is the single point of entry that exposes an API that customers use to send requests.**Azure Container Apps**is the environment that the workload team owns and uses to run business logic for the application.**SQL Managed Instance**is owned and managed by another team and is a critical dependency of the workload.**Azure Private Link**provides private connectivity between Azure Front Door and Container Apps deployments. SQL Managed Instance is also exposed to the application through a private endpoint. In this architecture, the API team defines an initial SL
[2] (The Protection of Information in Computer Systems - Basic Principles of Information Protection, Introducción) Return to front page | Accessibility | *1) General Observations:* As computers become better understood and more economical, every day brings new applications. Many of these new applications involve both storing information and simultaneous use by several individuals. The key concern in this paper is multiple use. For those applications in which all users should not have identical authority, some scheme is needed to ensure that the computer system implements the desired authority structure. For example, in an airline seat reservation system, a reservation agent might have authority to make reservations and to cancel reservations for people whose names he can supply. A flight boarding agent might have the additional authority to print out the list of all passengers who hold reservations on the flights for which he is responsible. The airline might wish to withhold from the reservation agent the authority to print out a list of reservations, so as to be sure that a request for a passenger list from a law enforcement agency is reviewed by the correct level of management. The airline example is one of protection of corporate information for corporate self-protection (or public interest
[3] (AWS Shared Responsibility Model, Introducción) Shared Responsibility Model - Amazon Web Services (AWS) Skip to main content AWS Cloud Security Security Services Use Cases Compliance Data Protection Blog Partners Resources
[4] (Shared responsibility and shared fate on Google Cloud, Help getting started) A key component of shared fate is the resources that we provide to help you get started, in a secure configuration in Google Cloud. Starting with a secure configuration helps reduce the issue of misconfigurations which is the root cause of most security breaches. Our resources include the following: - Enterprise foundations blueprint that discuss top security concerns and our top recommendations. Secure blueprints that let you deploy and maintain secure solutions using *infrastructure as code*(IaC). Blueprints have our security recommendations enabled by default. Many blueprints are created by Google security teams and managed as products. This support means that they're updated regularly, go through a rigorous testing process, and receive attestations from third-party testing groups. Blueprints include the enterprise foundations blueprint and the secured data warehouse blueprint.Google Cloud Well-Architected Framework recommendations for building security into your designs. Landing zone navigation guides that step you through the top decisions that you need to make to build a secure foundation for your workloads, including resource hierarchy, identity onboarding, security and key 
```
</details>

---

## tr-066 · tool · calculo_serie_tool

- [x] correcto

**Pregunta:** Mi aplicación necesita que funcionen a la vez almacenamiento de objetos (99%), servidor web (99.6%). ¿Qué disponibilidad total puedo esperar?

**Respuesta del dataset:**

Respuesta: La disponibilidad combinada de los dos componentes es del 98.604 %, lo que equivale a aproximadamente 20 minutos de inactividad por día.  
Puntos clave:
- Disponibilidad total = 99 % × 99.6 % = 98.604 %
- Tiempo de inactividad estimado: 20.10 min/día (≈5.10 días/año)  
Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Mi aplicación necesita que funcionen a la vez almacenamiento de objetos (99%), servidor web (99.6%). ¿Qué disponibilidad total puedo esperar?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 98.604, "disponibilidad_texto": "98.604 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 7337.376, "mes": 611.448, "semana": 140.7168, "dia": 20.1024}, "downtime_legible": {"anio": "5.10 días", "mes": "10.19 h", "semana": "2.35 h", "dia": "20.10 min"}}
```
</details>

---

## tr-011 · rag · seguridad_de_vs_en_la_nube_aws

- [x] correcto

**Pregunta:** ¿Quién protege la seguridad física de las instalaciones del centro de datos en AWS?

**Respuesta del dataset:**

Respuesta: En el modelo de responsabilidad compartida de AWS, la protección física de las instalaciones del centro de datos es responsabilidad de AWS.  
Puntos clave:
- AWS protege la infraestructura que incluye hardware, software, redes y las instalaciones físicas donde se ejecutan los servicios.  
- Esta responsabilidad corresponde a la seguridad “de” la nube, no al cliente.  
Fuentes:
- [AWS Shared Responsibility Model, AWS responsibility “Security of the Cloud”]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Quién protege la seguridad física de las instalaciones del centro de datos en AWS?
TIPO: rag
FRAGMENTOS:
[1] (AWS Shared Responsibility Model, Overview) Security and Compliance is a shared responsibility between AWS and the customer. This shared model can help relieve the customer’s operational burden as AWS operates, manages and controls the components from the host operating system and virtualization layer down to the physical security of the facilities in which the service operates. The customer assumes responsibility and management of the guest operating system (including updates and security patches), other associated application software as well as the configuration of the AWS provided security group firewall. Customers should carefully consider the services they choose as their responsibilities vary depending on the services used, the integration of those services into their IT environment, and applicable laws and regulations. The nature of this shared responsibility also provides the flexibility and customer control that permits the deployment. As shown in the chart below, this differentiation of responsibility is commonly referred to as Security “of” the Cloud versus Security “in” the Cloud.
[2] (AWS Shared Responsibility Model, AWS responsibility “Security of the Cloud”) AWS is responsible for protecting the infrastructure that runs all of the services offered in the AWS Cloud. This infrastructure is composed of the hardware, software, networking, and facilities that run AWS Cloud services.
[3] (AWS Shared Responsibility Model, Introducción) Shared Responsibility Model - Amazon Web Services (AWS) Skip to main content AWS Cloud Security Security Services Use Cases Compliance Data Protection Blog Partners Resources
[4] (AWS Shared Responsibility Model, Customer Specific) Controls which are solely the responsibility of the customer based on the application they are deploying within AWS services. Examples include: Service and Communications Protection or Zone Security which may require a customer to route or zone data within specific security environments.
```
</details>

---

## tr-028 · rag · definicion_disponibilidad_y_nueves_tabla

- [ ] CON DEFECTO: error de redacción: «soluciones exitosas» en vez de «solicitudes exitosas»

**Pregunta:** ¿Cómo se mide la disponibilidad contando solicitudes exitosas y fallidas?

**Respuesta del dataset:**

Respuesta: La disponibilidad se mide como el cociente entre el número de solicitudes exitosas y el total de solicitudes (exitosas + fallidas) en un periodo determinado, expresado en porcentaje. Este “request success rate” representa la proporción de trabajo completado sin errores y sirve como una aproximación razonable del tiempo de inactividad no planificado desde la perspectiva del usuario final. Cuando no se reciben solicitudes en un intervalo, ese intervalo se cuenta como 100 % disponible.  

Puntos clave:
- Disponibilidad = (soluciones exitosas / total de solicitudes) × 100 %.
- Se puede calcular sobre ventanas móviles (por ejemplo, un día) o periodos agregados (minuto, cinco minutos) y promediar para obtener la disponibilidad mensual.  

Fuentes:
- [Site Reliability Engineering - Cap. 3 Embracing Risk, Aggregate availability]
- [AWS Well-Architected Reliability Pillar - Availability, Availability]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Cómo se mide la disponibilidad contando solicitudes exitosas y fallidas?
TIPO: rag
FRAGMENTOS:
[1] (Site Reliability Engineering - Cap. 3 Embracing Risk, Aggregate availability) For example, a system that serves 2.5M requests in a day with a daily availability target of 99.99% can serve up to 250 errors and still hit its target for that given day. In a typical application, not all requests are equal: failing a new user sign-up request is different from failing a request polling for new email in the background. In many cases, however, availability calculated as the request success rate over all requests is a reasonable approximation of unplanned downtime, as viewed from the end-user perspective. Quantifying unplanned downtime as a request success rate also makes this availability metric more amenable for use in systems that do not typically serve end users directly. Most nonserving systems (e.g., batch, pipeline, storage, and transactional systems) have a well-defined notion of successful and unsuccessful units of work. Indeed, while the systems discussed in this chapter are primarily consumer and infrastructure serving systems, many of the same principles also apply to nonserving systems with minimal modification. For example, a batch process that extracts, transforms, and inserts the contents of one of our customer databases into a data warehouse to enabl
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Time-based availability) Using this formula over the period of a year, we can calculate the acceptable number of minutes of downtime to reach a given number of nines of availability. For example, a system with an availability target of 99.99% can be down for up to 52.56 minutes in a year and stay within its availability target; see Availability Table for a table. At Google, however, a time-based metric for availability is usually not meaningful because we are looking across globally distributed services. Our approach to fault isolation makes it very likely that we are serving at least a subset of traffic for a given service somewhere in the world at any given time (i.e., we are at least partially "up" at all times). Therefore, instead of using metrics around uptime, we define availability in terms of the *request success rate*. Aggregate availability shows how this yield-based metric is calculated over a rolling window (i.e., proportion of successful requests over a one-day window).
[3] (AWS Well-Architected Reliability Pillar - Availability, Availability) For your service it may be easier to count successful and failed requests instead of “time available for use”. In this case the following calculation can be used: This is often measured for one-minute or five-minute periods. Then a monthly uptime percentage (time-base availability measurement) can be calculated from the average of these periods. If no requests are received in a given period it is counted at 100% available for that time. **Calculating availability with hard dependencies.** Many systems have hard dependencies on other systems, where an interruption in a dependent system directly translates to an interruption of the invoking system. This is opposed to a soft dependency, where a failure of the dependent system is compensated for in the application. Where such hard dependencies occur, the invoking system’s availability is the product of the dependent systems’ availabilities. For example, if you have a system designed for 99.99% availability that has a hard dependency on two other independent systems that each are designed for 99.99% availability, the workload can theoretically achieve 99.97% availability: Availinvok × Avail dep1 × Avail = Avail *dep2*workload 99.99% × 9
[4] (AWS Well-Architected Reliability Pillar - Availability, Availability) *Availability* (also known as *service availability*) is both a commonly used metric to quantitatively measure resiliency, as well as a target resiliency objective. - **Availability**is the percentage of time that a workload is available for use. *Available for use* means that it performs its agreed function successfully when required. This percentage is calculated over a period of time, such as a month, year, or trailing three years. Applying the strictest possible interpretation, availability is reduced anytime that the application isn’t operating normally, including both scheduled and unscheduled interruptions. We define *availability* as follows: - Availability is a percentage uptime (such as 99.9%) over a period of time (commonly a month or year) - Common short-hand refers only to the “number of nines”; for example, “five nines” translates to being 99.999% available - Some customers choose to exclude scheduled service downtime (for example, planned maintenance) from the *Total Time*in the formula. However, this is not advised, as your users will likely want to use your service during these times. Here is a table of common application availability design goals and the maximum l
```
</details>

---

## tr-130 · rag_tool · calculo_y_concepto

- [x] correcto

**Pregunta:** Tuve 60 minutos de caída en un día: ¿qué disponibilidad logré? También quiero saber qué es un SLO.

**Respuesta del dataset:**

Respuesta: Con 60 minutos de caída en un día de 24 horas, la disponibilidad obtenida es del 95.833 %. Un SLO (Service‑Level Objective) es el objetivo de nivel de servicio que define la expectativa de disponibilidad o rendimiento que debe cumplir un servicio en un periodo determinado.  
Puntos clave:
- Disponibilidad calculada: 95.833 % (1 – 60 min / 1440 min).
- El SLO establece la meta de uptime que el servicio debe alcanzar, sirviendo como referencia para medir la fiabilidad.  
Fuentes:
- [Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget]
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Tuve 60 minutos de caída en un día: ¿qué disponibilidad logré? También quiero saber qué es un SLO.
TIPO: rag_tool
FRAGMENTOS:
[1] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. **Applies to this Azure Well-Architected Framework Reliability checklist recommendation:** RE:04 | Define reliability and recovery targets for your workload. Use the targets to inform your design and as the foundation of your health model. | ---| This guide describes the recommendations for defining availability and recovery target metrics for critical workloads and flows. You should derive reliability targets from workshop exercises with business stakeholders. Then refine those targets by monitoring and testing your workloads. Set realistic expectations with your internal stakeholders about workload reliability. Then they can use contractual agreements to communicate those expectations to customers. Realistic expectations also help stakeholders understand and support your architectural design decisions and know that you're designing to optimally meet the targets that you agree on. Consider using the following metrics to quantify your business requirements. Term | Definition | ---|---| Service-level objective 
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget) In order to base these decisions on objective data, the two teams jointly define a quarterly error budget based on the service’s service level objective, or SLO (see Service Level Objectives). The error budget provides a clear, objective metric that determines how unreliable the service is allowed to be within a single quarter. This metric removes the politics from negotiations between the SREs and the product developers when deciding how much risk to allow. Our practice is then as follows: - Product Management defines an SLO, which sets an expectation of how much uptime the service should have per quarter. - The actual uptime is measured by a neutral third party: our monitoring system. - The difference between these two numbers is the "budget" of how much "unreliability" is remaining for the quarter. - As long as the uptime measured is above the SLO—in other words, as long as there is error budget remaining—new releases can be pushed. For example, imagine that a service’s SLO is to successfully serve 99.999% of all queries per quarter. This means that the service’s error budget is a failure rate of 0.001% for a given quarter. If a problem causes us to fail 0.0002% of the expected 
[3] (Site Reliability Engineering - Cap. 3 Embracing Risk, Aggregate availability) For example, a system that serves 2.5M requests in a day with a daily availability target of 99.99% can serve up to 250 errors and still hit its target for that given day. In a typical application, not all requests are equal: failing a new user sign-up request is different from failing a request polling for new email in the background. In many cases, however, availability calculated as the request success rate over all requests is a reasonable approximation of unplanned downtime, as viewed from the end-user perspective. Quantifying unplanned downtime as a request success rate also makes this availability metric more amenable for use in systems that do not typically serve end users directly. Most nonserving systems (e.g., batch, pipeline, storage, and transactional systems) have a well-defined notion of successful and unsuccessful units of work. Indeed, while the systems discussed in this chapter are primarily consumer and infrastructure serving systems, many of the same principles also apply to nonserving systems with minimal modification. For example, a batch process that extracts, transforms, and inserts the contents of one of our customer databases into a data warehouse to enabl
[4] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) The duration for which the workload can perform the expected function without interruption until it fails. | Recovery time objective (RTO) | The maximum acceptable time that an application can be unavailable after an incident. | Recovery point objective (RPO) | The maximum acceptable duration of data loss during an incident. | **Reliability targets represent the desired quality goal of a workload,** as promised to its users and the business stakeholders. That goal includes both availability and recoverability of the workload. Keep in mind that reliability targets differ from performance targets, but you should include performance targets in reliability targets. Consider the following reliability targets: **Availability targets**define the quality standards for a system to remain accessible and functional. If it doesn't meet these standards, the system is considered unreliable. Use SLOs to help check whether your system meets these standards. Business and technical stakeholders collaborate to set realistic SLOs and consider factors like comparative analysis, user experience, and the workload profile.**Correctness targets**ensure that the workload properly performs its functions with
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "inversa", "disponibilidad_pct": 95.83333333333333, "disponibilidad_texto": "95.833 %", "metodo": "disponibilidad = 1 - minutos_de_caida / minutos_del_periodo"}
```
</details>

---

## tr-125 · rag_tool · calculo_y_concepto

- [x] correcto

**Pregunta:** Si mi servicio promete 98% de uptime, ¿cuánta inactividad acepta por mes? Y de paso explícame qué consecuencias tiene incumplir un SLA.

**Respuesta del dataset:**

Respuesta: Con un SLA del 98 % de disponibilidad, el tiempo máximo de inactividad permitido por mes es aproximadamente 14,6 horas (≈ 876 minutos). Incumplir el SLA genera consecuencias, típicamente financieras como multas o reembolsos, y también puede afectar la reputación del servicio.  
Puntos clave:
- 98 % de disponibilidad → ~14,6 h de inactividad mensual permitida.  
- Las consecuencias del incumplimiento suelen ser penales económicas y daño reputacional.  
Fuentes:
- [Site Reliability Engineering - Cap. 4 Service Level Objectives, Agreements]  
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Si mi servicio promete 98% de uptime, ¿cuánta inactividad acepta por mes? Y de paso explícame qué consecuencias tiene incumplir un SLA.
TIPO: rag_tool
FRAGMENTOS:
[1] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Agreements) Finally, SLAs are service level *agreements*: an explicit or implicit contract with your users that includes consequences of meeting (or missing) the SLOs they contain. The consequences are most easily recognized when they are financial—a rebate or a penalty—but they can take other forms. An easy way to tell the difference between an SLO and an SLA is to ask "what happens if the SLOs aren’t met?": if there is no explicit consequence, then you are almost certainly looking at an SLO.16 SRE doesn’t typically get involved in constructing SLAs, because SLAs are closely tied to business and product decisions. SRE does, however, get involved in helping to avoid triggering the consequences of missed SLOs. They can also help to define the SLIs: there obviously needs to be an objective way to measure the SLOs in the agreement, or disagreements will arise. Google Search is an example of an important service that doesn’t have an SLA for the public: we want everyone to use Search as fluidly and efficiently as possible, but we haven’t signed a contract with the whole world. Even so, there are still consequences if Search isn’t available—unavailability results in a hit to our reputation, as well 
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Forming Your Error Budget) In order to base these decisions on objective data, the two teams jointly define a quarterly error budget based on the service’s service level objective, or SLO (see Service Level Objectives). The error budget provides a clear, objective metric that determines how unreliable the service is allowed to be within a single quarter. This metric removes the politics from negotiations between the SREs and the product developers when deciding how much risk to allow. Our practice is then as follows: - Product Management defines an SLO, which sets an expectation of how much uptime the service should have per quarter. - The actual uptime is measured by a neutral third party: our monitoring system. - The difference between these two numbers is the "budget" of how much "unreliability" is remaining for the quarter. - As long as the uptime measured is above the SLO—in other words, as long as there is error budget remaining—new releases can be pushed. For example, imagine that a service’s SLO is to successfully serve 99.999% of all queries per quarter. This means that the service’s error budget is a failure rate of 0.001% for a given quarter. If a problem causes us to fail 0.0002% of the expected 
[3] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. **Applies to this Azure Well-Architected Framework Reliability checklist recommendation:** RE:04 | Define reliability and recovery targets for your workload. Use the targets to inform your design and as the foundation of your health model. | ---| This guide describes the recommendations for defining availability and recovery target metrics for critical workloads and flows. You should derive reliability targets from workshop exercises with business stakeholders. Then refine those targets by monitoring and testing your workloads. Set realistic expectations with your internal stakeholders about workload reliability. Then they can use contractual agreements to communicate those expectations to customers. Realistic expectations also help stakeholders understand and support your architectural design decisions and know that you're designing to optimally meet the targets that you agree on. Consider using the following metrics to quantify your business requirements. Term | Definition | ---|---| Service-level objective 
[4] (Azure Well-Architected - Reliability metrics (composite SLAs), Set availability objectives) The overall SLO of a workload reflects the **holistic quality, including all its dependencies.** A mature declaration of the SLO should indicate the overall business target for that workload, not just a composite of those dependencies. For example, if customers expect 99.99% availability, the overall SLO should aim for that goal, even if one part only achieves 99.80%. Stakeholders evaluate the customer experience and consider how downtime affects revenue. They compare this loss to the cost of designing and operating the business flow. Decision makers then decide if they should spend more money on reliability to avoid revenue loss and maintain their reputation. Workload owners **use financial goals to determine objectives.** Business requirements map to measurable metrics. The goal is to identify a set of factors that influence the quality of the customer experience. Workload architects **make many technical decisions based on SLOs.** SLOs can: Serve as critical input into architectural decisions when you consider other dependencies. Provide a near real-time view and shared understanding of the health of a workload to enable objective discussions. They also help the workload team pr
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "downtime", "disponibilidad_texto": "98.000 %", "metodo": "downtime = (1 - disponibilidad) x duración del periodo (año = 365 días; mes = año/12)", "downtime_minutos": {"anio": 10512.0, "mes": 876.0, "semana": 201.6, "dia": 28.8}, "downtime_legible": {"anio": "7.30 días", "mes": "14.60 h", "semana": "3.36 h", "dia": "28.80 min"}}
```
</details>

---

## tr-021 · rag · siempre_del_cliente_datos_e_identidades

- [ ] CON DEFECTO: detalle sin respaldo en los fragmentos («cifrado de infraestructura»)

**Pregunta:** ¿Quién es responsable de los datos en la nube: clasificación, protección y cifrado?

**Respuesta del dataset:**

Respuesta: La responsabilidad de clasificar, proteger y cifrar los datos en la nube recae en el cliente, quien debe aplicar los controles de seguridad adecuados según su caso de uso y las regulaciones aplicables. El proveedor de la nube ofrece controles predeterminados (como cifrado de infraestructura), pero el cliente sigue siendo quien debe garantizar que sus datos cumplan con los requisitos de clasificación y protección.

Puntos clave:
- El cliente es responsable de la clasificación y protección de sus datos en la nube.  
- El proveedor brinda controles de seguridad predeterminados, pero la gestión final corresponde al cliente.

Fuentes:
- [Shared responsibility and shared fate on Google Cloud, Defined by location]  
- [AWS Shared Responsibility Model, Applying the AWS Shared Responsibility Model in Practice]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Quién es responsable de los datos en la nube: clasificación, protección y cifrado?
TIPO: rag
FRAGMENTOS:
[1] (Shared responsibility and shared fate on Google Cloud, Defined by location) Depending on your business scenario, you might need to consider your responsibilities based on the location of your business offices, your customers, and your data. Different countries and regions have created regulations that inform how you can process and store your customer's data. For example, if your business has customers who reside in the European Union, your business might need to abide by the requirements that are described in the General Data Protection Regulation (GDPR), and you might be obligated to keep your customer data in the EU itself. In this circumstance, you are responsible for ensuring that the data that you collect remains in the Google Cloud regions in the EU. For more information about how we meet our GDPR obligations, see GDPR and Google Cloud. For information about the requirements related to your region, see Compliance offerings. If your scenario is particularly complicated, we recommend speaking with our sales team or one of our partners to help you evaluate your security responsibilities.
[2] (AWS Shared Responsibility Model, Applying the AWS Shared Responsibility Model in Practice) Once a customer understands the AWS Shared Responsibility Model and how it generally applies to operating in the cloud, they must determine how it applies to their use case. Customer responsibility varies based on many factors, including the AWS services and Regions they choose, the integration of those services into their IT environment, and the laws and regulations applicable to their organization and workload. The following exercises can help customers in determining the distribution of responsibility based on specific use case: Get started 9
[3] (Shared responsibility and shared fate on Google Cloud, Defined by industry and regulatory framework) Various industries have regulatory frameworks that define the security controls that must be in place. When you move your workloads to the cloud, you must understand the following: - Which security controls are your responsibility - Which security controls are available as part of the cloud offering - Which default security controls are inherited Inherited security controls (such as our default encryption and infrastructure controls) are controls that you can provide as part of your evidence of your security posture to auditors and regulators. For example, the Payment Card Industry Data Security Standard (PCI DSS) defines regulations for payment processors. When you move your business to the cloud, these regulations are shared between you and your CSP. To understand how PCI DSS responsibilities are shared between you and Google Cloud, see Google Cloud: PCI DSS Shared Responsibility Matrix. As another example, in the United States, the Health Insurance Portability and Accountability Act (HIPAA) has set standards for handling electronic personal health information (PHI). These responsibilities are also shared between the CSP and you. For more information on how Google Cloud meets our
[4] (AWS Shared Responsibility Model, Introducción) Shared Responsibility Model - Amazon Web Services (AWS) Skip to main content AWS Cloud Security Security Services Use Cases Compliance Data Protection Blog Partners Resources
```
</details>

---

## tr-039 · rag · autenticacion_vs_autorizacion

- [x] correcto

**Pregunta:** ¿Qué es un principal en un sistema de protección de información?

**Respuesta del dataset:**

Respuesta: Un principal es la entidad responsable de las actividades de un procesador virtual, es decir, el sujeto al que se le atribuye la rendición de cuentas por esas acciones. En la mayoría de los casos corresponde al usuario externo al sistema, aunque pueden existir otros tipos de principales para separar responsabilidades y aplicar el principio de menor privilegio.  
Puntos clave:
- Es la entidad que permite establecer la rendición de cuentas de un procesador virtual.  
- Normalmente representa al usuario externo, pero puede variar para aislar accesos a información sensible.  
Fuentes:
- [The Protection of Information in Computer Systems - Basic Principles of Information Protection, Introducción]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Qué es un principal en un sistema de protección de información?
TIPO: rag
FRAGMENTOS:
[1] (The Protection of Information in Computer Systems - Basic Principles of Information Protection, Introducción) in addition to the information inside the impenetrable wall, there are two other things that must be protected: the guard's authorization information, and the association between a user and the unforgeable label or set of tickets associated with his virtual processors. Since an association with some user is essential for establishing accountability for the actions of a virtual processor, it is useful to introduce an abstraction for that accountability--the *principal*. A principal is, by definition, the entity accountable for the activities of a virtual processor.20 In the situations discussed so far, the principal corresponds to the user outside the system. However, there are situations in which a one-to-one correspondence of individuals with principals is not adequate. For example, a user may be accountable for some very valuable information and authorized to use it. On the other hand, on some occasion he may wish to use the computer for some purpose unrelated to the valuable information. To prevent accidents, he may wish to identify himself with a different principal, one that does not have access to the valuable information--following the principle of least privilege. In this c
[2] (Security best practices in IAM, Establish permissions guardrails across multiple accounts) As you scale your workloads, separate them by using multiple accounts that are managed with AWS Organizations. We recommend that you use AWS Organizations service control policies (SCPs) to establish permissions guardrails to control access for all principals (IAM roles and users) across your accounts. We recommend that you use AWS Organizations resource control policies (RCPs) to establish permissions guardrails to control access for AWS resources across your organization. SCPs and RCPs are types of organization policies that you can use to manage permissions in your organization at the AWS organization, organizational unit (OU), or account level. However, SCPs and RCPs alone are insufficient to grant permissions to principals and resources in your organization. No permissions are granted by SCPs and RCPs. To grant permissions, you must attach identity-based or resource-based policies to IAM users, IAM roles, or the resources in your accounts. For more information, see SRA building blocks — AWS Organizations, accounts, and guardrails.
[3] (What is Azure role-based access control (Azure RBAC)?, Security principal) A *security principal* is an object that represents a user, group, service principal, or managed identity that is requesting access to Azure resources. You can assign a role to any of these security principals.
[4] (IAM overview, Policy inheritance) who can access a resource, you need to also view**. To get a complete list of the principals that have access to the resource, you need to view the resource's allow policy*all*of the allow policies that affect the resource*and*the resource's ancestors' allow policies. The union of all of these policies is called the*effective allow policy*. For more information about policy inheritance for allow policies, see Using resource hierarchy for access control.
```
</details>

---

## tr-013 · rag · reparto_iaas_paas_saas_nist

- [x] correcto con reserva: respuesta fiel a los fragmentos, pero la definición sí está en el corpus (fallo de recuperación)

**Pregunta:** ¿Cómo define NIST el modelo de servicio IaaS?

**Respuesta del dataset:**

Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
- No se dispone de la definición de IaaS según NIST en los fragmentos proporcionados.  
Fuentes:

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Cómo define NIST el modelo de servicio IaaS?
TIPO: rag
FRAGMENTOS:
[1] (The NIST Definition of Cloud Computing (SP 800-145), p. 5) 1 1. Introduction 1.1 Authority The National Institute of Standards and Technology (NIST) developed this document in furtherance of its statutory responsibilities under the Federal Information Security Management Act (FISMA) of 2002, Public Law 107-347. NIST is responsible for developing standards and guidelines, including minimum requirements, for providing adequate information security for all agency operations and assets; but such standards and guidelines shall not apply to national security systems. This guideline is consistent with the requirements of the Office of Management and Budget (OMB) Circular A-130, Section 8b(3), “Securing Agency Information Systems,” as analyzed in A-130, Appendix IV: Analysis of Key Sections. Supplemental information is provided in A-130, Appendix III. This guideline has been prepared for use by Federal agencies. It may be used by nongovernmental organizations on a voluntary basis and is not subject to copyright, though attribution is desired. Nothing in this document should be taken to contradict standards and guidelines made mandatory and binding on Federal agencies by the Secretary of Commerce under statutory authority, nor should these guidelin
[2] (The NIST Definition of Cloud Computing (SP 800-145), p. 2) NIST Special Publication 800-145 The NIST Definition of Cloud Computing Peter Mell Timothy Grance C O M P U T E R S E C U R I T Y Computer Security Division Information Technology Laboratory National Institute of Standards and Technology Gaithersburg, MD 20899-8930 September 2011 U.S. Department of Commerce Rebecca M. Blank, Acting Secretary National Institute of Standards and Technology Patrick D. Gallagher, Under Secretary for Standards and Technology and Director
[3] (The NIST Definition of Cloud Computing (SP 800-145), p. 1) The NIST Definition of Cloud Computing Recommendations of the National Institute of Standards and Technology Peter Mell Timothy Grance Special Publication 800-145
[4] (The NIST Definition of Cloud Computing (SP 800-145), p. 4) iii Acknowledgements The authors Peter Mell and Timothy Grance of the National Institute of Standards and Technology (NIST) would like to thank the many experts in industry and government who contributed their thoughts to the creation and review of this definition. We especially acknowledge Murugiah Souppaya and Lee Badger, also of NIST, and Wayne Jansen of Booz Allen Hamilton, whose advice and technical insight assisted this effort. Errata The following changes have been incorporated into Special Publication 800-145, as of the date indicated in the table. DATE TYPE CHANGE PAGE NUMBER 4/27/2012 Editorial Corrected page number from “2” to “1” 1
```
</details>

---

## tr-083 · tool · calculo_paralelo_tool

- [ ] CON DEFECTO: el texto dice que se usó la fórmula en serie, pero son nodos redundantes (paralelo); el número es correcto

**Pregunta:** Mis nodos redundantes e independientes tienen 99.99% y 98.5%. ¿Qué SLA efectivo ofrece el conjunto?

**Respuesta del dataset:**

Respuesta: El SLA efectivo del conjunto de nodos redundantes e independientes es del 99.999850 %, lo que equivale a un tiempo de inactividad anual de aproximadamente 47.30 segundos. Este valor se obtuvo combinando las disponibilidades de 99.99 % y 98.5 % mediante la fórmula de disponibilidad en serie, donde ambos nodos deben estar operativos.

Puntos clave:
- Disponibilidad combinada: 99.999850 %
- Tiempo de inactividad anual estimado: 47.30 segundos

Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Mis nodos redundantes e independientes tienen 99.99% y 98.5%. ¿Qué SLA efectivo ofrece el conjunto?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 99.99985, "disponibilidad_texto": "99.999850 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 0.7884, "mes": 0.0657, "semana": 0.01512, "dia": 0.00216}, "downtime_legible": {"anio": "47.30 s", "mes": "3.94 s", "semana": "907.20 ms", "dia": "129.60 ms"}}
```
</details>

---

## tr-154 · rag · sin_informacion

- [ ] CON DEFECTO: puntos clave vacíos («- ») en una negativa

**Pregunta:** ¿Cuál es la diferencia entre TCP y UDP?

**Respuesta del dataset:**

Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
- 
- 
Fuentes:

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Cuál es la diferencia entre TCP y UDP?
TIPO: rag
FRAGMENTOS:
[1] (The Protection of Information in Computer Systems - Basic Principles of Information Protection, Introducción) statistical aggregations of data but not to any individual data item. This area of protection raises questions about the possibility of discerning information by statistical tests and by examining indexes, without ever having direct access to the data itself. Protection based on content is the subject of a variety of recent or current research projects [22]-[25] and will not be explored in this tutorial. e) Putting strings on information: The foregoing three levels have been concerned with establishing conditions for the release of information to an executing program. The fourth level of capability is to maintain some control over the user of the information even *after* it has been released. Such control is desired, for example, in releasing income information to a tax advisor; constraints should prevent him from passing the information on to a firm which prepares mailing lists. The printed labels on classified military information declaring a document to be "Top Secret" are another example of a constraint on information after its release to a person authorized to receive it. One may not (without risking severe penalties) release such information to others, and the label serves as
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Cost) Cost is often the key factor in determining the appropriate availability target for a service. Ads is in a particularly good position to make this trade-off because request successes and failures can be directly translated into revenue gained or lost. In determining the availability target for each service, we ask questions such as: - If we were to build and operate these systems at one more nine of availability, what would our incremental increase in revenue be? - Does this additional revenue offset the cost of reaching that level of reliability? To make this trade-off equation more concrete, consider the following cost/benefit for an example service where each request has equal value: - Proposed improvement in availability target: 99.9% → 99.99% - Proposed increase in availability: 0.09% - Service revenue: $1M - Value of improved availability: $1M * 0.0009 = $900 In this case, if the cost of improving availability by one nine is less than $900, it is worth the investment. If the cost is greater than $900, the costs will exceed the projected increase in revenue. It may be harder to set these targets when we do not have a simple translation function between reliability and revenue.
[3] (The Protection of Information in Computer Systems - Basic Principles of Information Protection, Introducción) this category--for example, the Disk Operating System for the IBM System 370 [9]. Our definition of protection, which excludes features usable only for mistake prevention, is important here since it is common for unprotected systems to contain a variety of mistake-prevention features. These may provide just enough control that any breach of control is likely to be the result of a deliberate act rather than an accident. Nevertheless, it would be a mistake to claim that such systems provide any security.5 b) All-or-nothing systems: These are systems that provide isolation of users, sometimes moderated by total sharing of some pieces of information. If only isolation is provided, the user of such a system might just as well be using his own private computer, as far as protection and sharing of information are concerned. More commonly, such systems also have public libraries to which every user may have access. In some cases the public library mechanism may be extended to accept user contributions, but still on the basis that all users have equal access. Most of the first generation of commercial timesharing systems provide a protection scheme with this level of function. Examples incl
[4] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Aggregation) For simplicity and usability, we often aggregate raw measurements. This needs to be done carefully. Some metrics are seemingly straightforward, like the number of requests *per second* served, but even this apparently straightforward measurement implicitly aggregates data over the measurement window. Is the measurement obtained once a second, or by averaging requests over a minute? The latter may hide much higher instantaneous request rates in bursts that last for only a few seconds. Consider a system that serves 200 requests/s in even-numbered seconds, and 0 in the others. It has the same average load as one that serves a constant 100 requests/s, but has an *instantaneous* load that is twice as large as the *average* one. Similarly, averaging request latencies may seem attractive, but obscures an important detail: it’s entirely possible for most of the requests to be fast, but for a long tail of requests to be much, much slower. Most metrics are better thought of as *distributions* rather than averages. For example, for a latency SLI, some requests will be serviced quickly, while others will invariably take longer—sometimes much longer. A simple average can obscure these tail late
```
</details>

---

## tr-009 · rag · seguridad_de_vs_en_la_nube_aws

- [x] correcto

**Pregunta:** ¿Quién debe aplicar parches al sistema operativo invitado en AWS?

**Respuesta del dataset:**

Respuesta: La responsabilidad de aplicar los parches al sistema operativo invitado recae en el cliente, quien debe gestionar las actualizaciones y correcciones de seguridad del SO del guest.
Puntos clave:
- El cliente administra el sistema operativo invitado, incluyendo actualizaciones y parches de seguridad. 
- AWS solo se encarga del parcheo de la infraestructura subyacente, no del SO del guest.
Fuentes:
- [AWS Shared Responsibility Model, Overview]
- [AWS Shared Responsibility Model, Customer responsibility “Security in the Cloud”]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Quién debe aplicar parches al sistema operativo invitado en AWS?
TIPO: rag
FRAGMENTOS:
[1] (AWS Shared Responsibility Model, Overview) Security and Compliance is a shared responsibility between AWS and the customer. This shared model can help relieve the customer’s operational burden as AWS operates, manages and controls the components from the host operating system and virtualization layer down to the physical security of the facilities in which the service operates. The customer assumes responsibility and management of the guest operating system (including updates and security patches), other associated application software as well as the configuration of the AWS provided security group firewall. Customers should carefully consider the services they choose as their responsibilities vary depending on the services used, the integration of those services into their IT environment, and applicable laws and regulations. The nature of this shared responsibility also provides the flexibility and customer control that permits the deployment. As shown in the chart below, this differentiation of responsibility is commonly referred to as Security “of” the Cloud versus Security “in” the Cloud.
[2] (AWS Shared Responsibility Model, Customer responsibility “Security in the Cloud”) Customer responsibility will be determined by the AWS Cloud services that a customer selects. This determines the amount of configuration work the customer must perform as part of their security responsibilities. For example, a service such as Amazon Elastic Compute Cloud (Amazon EC2) is categorized as Infrastructure as a Service (IaaS) and, as such, requires the customer to perform all of the necessary security configuration and management tasks. Customers that deploy an Amazon EC2 instance are responsible for management of the guest operating system (including updates and security patches), any application software or utilities installed by the customer on the instances, and the configuration of the AWS-provided firewall (called a security group) on each instance. For abstracted services, such as Amazon S3 and Amazon DynamoDB, AWS operates the infrastructure layer, the operating system, and platforms, and customers access the endpoints to store and retrieve data. Customers are responsible for managing their data (including encryption options), classifying their assets, and using IAM tools to apply the appropriate permissions. This customer/AWS shared responsibility model also ext
[3] (AWS Shared Responsibility Model, Shared Controls) Controls which apply to both the infrastructure layer and customer layers, but in completely separate contexts or perspectives. In a shared control, AWS provides the requirements for the infrastructure and the customer must provide their own control implementation within their use of AWS services. Examples include: Patch Management – AWS is responsible for patching and fixing flaws within the infrastructure, but customers are responsible for patching their guest OS and applications. Configuration Management – AWS maintains the configuration of its infrastructure devices, but a customer is responsible for configuring their own guest operating systems, databases, and applications. Awareness & Training - AWS trains AWS employees, but a customer must train their own employees.
[4] (AWS Shared Responsibility Model, Introducción) Shared Responsibility Model - Amazon Web Services (AWS) Skip to main content AWS Cloud Security Security Services Use Cases Compliance Data Protection Blog Partners Resources
```
</details>

---

## tr-123 · rag_tool · calculo_y_concepto

- [x] correcto

**Pregunta:** Si mi servicio promete 99.8% de uptime, ¿cuánta inactividad acepta por semana? Y de paso explícame qué es la disponibilidad de un servicio.

**Respuesta del dataset:**

Respuesta: La disponibilidad es el porcentaje de tiempo que un servicio está operativo y puede cumplir su función acordada; se mide típicamente como tiempo activo sobre el total del periodo considerado. Con un objetivo del 99.8 % de uptime, la inactividad aceptada en una semana es de 20.16 minutos.  

Puntos clave:
- Disponibilidad = porcentaje de tiempo que el servicio está disponible para su uso.  
- 99.8 % de disponibilidad implica 20.16 min de downtime por semana.  

Fuentes:
- [AWS Well-Architected Reliability Pillar - Availability, Availability]  
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Si mi servicio promete 99.8% de uptime, ¿cuánta inactividad acepta por semana? Y de paso explícame qué es la disponibilidad de un servicio.
TIPO: rag_tool
FRAGMENTOS:
[1] (AWS Well-Architected Reliability Pillar - Availability, Availability) *Availability* (also known as *service availability*) is both a commonly used metric to quantitatively measure resiliency, as well as a target resiliency objective. - **Availability**is the percentage of time that a workload is available for use. *Available for use* means that it performs its agreed function successfully when required. This percentage is calculated over a period of time, such as a month, year, or trailing three years. Applying the strictest possible interpretation, availability is reduced anytime that the application isn’t operating normally, including both scheduled and unscheduled interruptions. We define *availability* as follows: - Availability is a percentage uptime (such as 99.9%) over a period of time (commonly a month or year) - Common short-hand refers only to the “number of nines”; for example, “five nines” translates to being 99.999% available - Some customers choose to exclude scheduled service downtime (for example, planned maintenance) from the *Total Time*in the formula. However, this is not advised, as your users will likely want to use your service during these times. Here is a table of common application availability design goals and the maximum l
[2] (Site Reliability Engineering - Cap. 3 Embracing Risk, Time-based availability) Using this formula over the period of a year, we can calculate the acceptable number of minutes of downtime to reach a given number of nines of availability. For example, a system with an availability target of 99.99% can be down for up to 52.56 minutes in a year and stay within its availability target; see Availability Table for a table. At Google, however, a time-based metric for availability is usually not meaningful because we are looking across globally distributed services. Our approach to fault isolation makes it very likely that we are serving at least a subset of traffic for a given service somewhere in the world at any given time (i.e., we are at least partially "up" at all times). Therefore, instead of using metrics around uptime, we define availability in terms of the *request success rate*. Aggregate availability shows how this yield-based metric is calculated over a rolling window (i.e., proportion of successful requests over a one-day window).
[3] (AWS Well-Architected Reliability Pillar - Availability, Availability) For your service it may be easier to count successful and failed requests instead of “time available for use”. In this case the following calculation can be used: This is often measured for one-minute or five-minute periods. Then a monthly uptime percentage (time-base availability measurement) can be calculated from the average of these periods. If no requests are received in a given period it is counted at 100% available for that time. **Calculating availability with hard dependencies.** Many systems have hard dependencies on other systems, where an interruption in a dependent system directly translates to an interruption of the invoking system. This is opposed to a soft dependency, where a failure of the dependent system is compensated for in the application. Where such hard dependencies occur, the invoking system’s availability is the product of the dependent systems’ availabilities. For example, if you have a system designed for 99.99% availability that has a hard dependency on two other independent systems that each are designed for 99.99% availability, the workload can theoretically achieve 99.97% availability: Availinvok × Avail dep1 × Avail = Avail *dep2*workload 99.99% × 9
[4] (Site Reliability Engineering - Cap. 4 Service Level Objectives, Indicators) An SLI is a service level *indicator*—a carefully defined quantitative measure of some aspect of the level of service that is provided. Most services consider *request latency*—how long it takes to return a response to a request—as a key SLI. Other common SLIs include the *error rate*, often expressed as a fraction of all requests received, and *system throughput*, typically measured in requests per second. The measurements are often aggregated: i.e., raw data is collected over a measurement window and then turned into a rate, average, or percentile. Ideally, the SLI directly measures a service level of interest, but sometimes only a proxy is available because the desired measure may be hard to obtain or interpret. For example, client-side latency is often the more user-relevant metric, but it might only be possible to measure latency at the server. Another kind of SLI important to SREs is *availability*, or the fraction of the time that a service is usable. It is often defined in terms of the fraction of well-formed requests that succeed, sometimes called *yield*. (*Durability*—the likelihood that data will be retained over a long period of time—is equally important for data stora
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "downtime", "disponibilidad_texto": "99.800 %", "metodo": "downtime = (1 - disponibilidad) x duración del periodo (año = 365 días; mes = año/12)", "downtime_minutos": {"anio": 1051.2, "mes": 87.6, "semana": 20.16, "dia": 2.88}, "downtime_legible": {"anio": "17.52 h", "mes": "1.46 h", "semana": "20.16 min", "dia": "2.88 min"}}
```
</details>

---

## tr-085 · tool · calculo_paralelo_tool

- [x] correcto

**Pregunta:** Mis nodos redundantes e independientes tienen 99.999%, 99.99% y 99.95%. ¿Qué SLA efectivo ofrece el conjunto?

**Respuesta del dataset:**

Respuesta: El SLA efectivo del conjunto de nodos redundantes e independientes es del 99.999999999950 % de disponibilidad, lo que equivale a un tiempo de inactividad anual de aproximadamente 0.02 ms.  
Puntos clave:
- Disponibilidad combinada: 99.999999999950 %
- Tiempo de inactividad anual estimado: 0.02 ms  
Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: Mis nodos redundantes e independientes tienen 99.999%, 99.99% y 99.95%. ¿Qué SLA efectivo ofrece el conjunto?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 99.99999999995, "disponibilidad_texto": "99.9999999999500 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 2.628e-07, "mes": 2.19e-08, "semana": 5.04e-09, "dia": 7.2e-10}, "downtime_legible": {"anio": "0.02 ms", "mes": "0.00 ms", "semana": "0.00 ms", "dia": "0.00 ms"}}
```
</details>

---

## tr-019 · rag · reparto_iaas_paas_saas_nist

- [x] correcto con reserva: respuesta fiel a los fragmentos, pero la definición sí está en el corpus (fallo de recuperación)

**Pregunta:** ¿Qué es una nube privada según NIST?

**Respuesta del dataset:**

Respuesta: No encontré información suficiente en el corpus.  
Puntos clave:
-  
Fuentes:

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Qué es una nube privada según NIST?
TIPO: rag
FRAGMENTOS:
[1] (The NIST Definition of Cloud Computing (SP 800-145), p. 5) 1 1. Introduction 1.1 Authority The National Institute of Standards and Technology (NIST) developed this document in furtherance of its statutory responsibilities under the Federal Information Security Management Act (FISMA) of 2002, Public Law 107-347. NIST is responsible for developing standards and guidelines, including minimum requirements, for providing adequate information security for all agency operations and assets; but such standards and guidelines shall not apply to national security systems. This guideline is consistent with the requirements of the Office of Management and Budget (OMB) Circular A-130, Section 8b(3), “Securing Agency Information Systems,” as analyzed in A-130, Appendix IV: Analysis of Key Sections. Supplemental information is provided in A-130, Appendix III. This guideline has been prepared for use by Federal agencies. It may be used by nongovernmental organizations on a voluntary basis and is not subject to copyright, though attribution is desired. Nothing in this document should be taken to contradict standards and guidelines made mandatory and binding on Federal agencies by the Secretary of Commerce under statutory authority, nor should these guidelin
[2] (The NIST Definition of Cloud Computing (SP 800-145), p. 2) NIST Special Publication 800-145 The NIST Definition of Cloud Computing Peter Mell Timothy Grance C O M P U T E R S E C U R I T Y Computer Security Division Information Technology Laboratory National Institute of Standards and Technology Gaithersburg, MD 20899-8930 September 2011 U.S. Department of Commerce Rebecca M. Blank, Acting Secretary National Institute of Standards and Technology Patrick D. Gallagher, Under Secretary for Standards and Technology and Director
[3] (The NIST Definition of Cloud Computing (SP 800-145), p. 1) The NIST Definition of Cloud Computing Recommendations of the National Institute of Standards and Technology Peter Mell Timothy Grance Special Publication 800-145
[4] (The NIST Definition of Cloud Computing (SP 800-145), p. 6) 2 2. The NIST Definition of Cloud Computing Cloud computing is a model for enabling ubiquitous, convenient, on-demand network access to a shared pool of configurable computing resources (e.g., networks, servers, storage, applications, and services) that can be rapidly provisioned and released with minimal management effort or service provider interaction. This cloud model is composed of five essential characteristics, three service models, and four deployment models. Essential Characteristics: On-demand self-service. A consumer can unilaterally provision computing capabilities, such as server time and network storage, as needed automatically without requiring human interaction with each service provider. Broad network access. Capabilities are available over the network and accessed through standard mechanisms that promote use by heterogeneous thin or thick client platforms (e.g., mobile phones, tablets, laptops, and workstations). Resource pooling. The provider’s computing resources are pooled to serve multiple consumers using a multi-tenant model, with different physical and virtual resources dynamically assigned and reassigned according to consumer demand. There is a sense of loc
```
</details>

---

## tr-037 · rag · slo_sli_sla_diferencias

- [x] correcto

**Pregunta:** ¿Qué es el RTO y qué es el RPO?

**Respuesta del dataset:**

Respuesta: El RTO (Recovery Time Objective) es el tiempo máximo aceptable que una aplicación puede estar indisponible después de un incidente. El RPO (Recovery Point Objective) es la duración máxima aceptable de pérdida de datos durante un incidente.  
Puntos clave:
- RTO define el límite de tiempo de inactividad permitido.
- RPO define el límite de datos que se pueden perder.  
Fuentes:
- [Azure Well-Architected - Reliability metrics (composite SLAs), Introducción]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: ¿Qué es el RTO y qué es el RPO?
TIPO: rag
FRAGMENTOS:
[1] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) The duration for which the workload can perform the expected function without interruption until it fails. | Recovery time objective (RTO) | The maximum acceptable time that an application can be unavailable after an incident. | Recovery point objective (RPO) | The maximum acceptable duration of data loss during an incident. | **Reliability targets represent the desired quality goal of a workload,** as promised to its users and the business stakeholders. That goal includes both availability and recoverability of the workload. Keep in mind that reliability targets differ from performance targets, but you should include performance targets in reliability targets. Consider the following reliability targets: **Availability targets**define the quality standards for a system to remain accessible and functional. If it doesn't meet these standards, the system is considered unreliable. Use SLOs to help check whether your system meets these standards. Business and technical stakeholders collaborate to set realistic SLOs and consider factors like comparative analysis, user experience, and the workload profile.**Correctness targets**ensure that the workload properly performs its functions with
[2] (Azure Well-Architected - Reliability metrics (composite SLAs), Introducción) Note Access to this page requires authorization. You can try signing in or changing directories. Access to this page requires authorization. You can try changing directories. **Applies to this Azure Well-Architected Framework Reliability checklist recommendation:** RE:04 | Define reliability and recovery targets for your workload. Use the targets to inform your design and as the foundation of your health model. | ---| This guide describes the recommendations for defining availability and recovery target metrics for critical workloads and flows. You should derive reliability targets from workshop exercises with business stakeholders. Then refine those targets by monitoring and testing your workloads. Set realistic expectations with your internal stakeholders about workload reliability. Then they can use contractual agreements to communicate those expectations to customers. Realistic expectations also help stakeholders understand and support your architectural design decisions and know that you're designing to optimally meet the targets that you agree on. Consider using the following metrics to quantify your business requirements. Term | Definition | ---|---| Service-level objective 
[3] (Azure Well-Architected - Reliability metrics (composite SLAs), Determine the overall composite SLO result) **The overall composite SLO target is set at 99.45%, which is equivalent to approximately four hours of downtime per month.** To meet the SLO target of only four hours of unavailability per month, the workload team establishes an on-call rotation. Both customer support and synthetic transaction monitoring can invoke on-call site reliability engineering (SRE) support to promptly start recovery steps to address SLO problems.
[4] (Azure Well-Architected - Reliability metrics (composite SLAs), Define recovery metrics) Definitions for realistic recovery targets, like RTO, RPO, MTTR, and MTBF metrics, rely on your failure mode analysis and your plans and testing for business continuity and disaster recovery. When you define these targets, factor in the platform-provided recovery guarantees. Microsoft publishes RTO and RPO guarantees only for some products, like Azure SQL Database. Before you finish this work, discuss aspirational targets with stakeholders, and ensure that your architecture design supports the recovery targets to the best of your understanding. Clearly communicate to stakeholders that any flows or entire workloads that aren't thoroughly tested for recovery metrics shouldn't have guaranteed SLAs. Make sure that stakeholders understand that recovery targets can change over time as workloads are updated. The workload can become more complex as you add customers or as you adopt new technologies to improve the customer experience. These changes can increase or decrease your recovery metrics. Note MTBF can be challenging to define and guarantee. Platform as a service (PaaS) or SaaS models can fail and recover without any notification from the cloud provider, and the process can be comple
```
</details>

---

## tr-093 · tool · calculo_combinado_tool

- [ ] CON DEFECTO: explica una multiplicación en serie que no da el resultado mostrado; el número de la herramienta es correcto

**Pregunta:** La entrada pasa por un cola de mensajes (99.2%) y luego por dos balanceador en paralelo (99.99% y 99.97%). ¿Cuál es la disponibilidad de punta a punta?

**Respuesta del dataset:**

Respuesta: La disponibilidad de punta a punta es 99.200 %.
Puntos clave:
- Se multiplican las disponibilidades en serie: 99.2 % × 99.99 % × 99.97 %.
- El cálculo da 99.199997024 %, redondeado a 99.200 %.
Fuentes:
- [Herramienta: calculadora de SLA]

<details><summary>Prompt con fragmentos</summary>

```
PREGUNTA: La entrada pasa por un cola de mensajes (99.2%) y luego por dos balanceador en paralelo (99.99% y 99.97%). ¿Cuál es la disponibilidad de punta a punta?
TIPO: tool
RESULTADO_HERRAMIENTA: {"ok": true, "operacion": "sla_compuesto", "disponibilidad_pct": 99.199997024, "disponibilidad_texto": "99.200 %", "metodo": "serie: A = A1 x A2 x ... x An (todos deben funcionar); paralelo: A = 1 - (1-A1)(1-A2)...(1-An) (basta que uno funcione)", "downtime_minutos": {"anio": 4204.815641856, "mes": 350.401303488, "semana": 80.6402999808, "dia": 11.5200428544}, "downtime_legible": {"anio": "2.92 días", "mes": "5.84 h", "semana": "1.34 h", "dia": "11.52 min"}}
```
</details>

---

