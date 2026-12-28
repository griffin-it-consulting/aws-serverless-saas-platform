<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.es.png" alt="AWS 04/07 · AWS Serverless SaaS Platform" width="100%"></a>

# AWS Serverless SaaS Platform

**¿Qué ocurre si una tarea se repite o si otro cliente intenta acceder a ella?**

[![Estado de las pruebas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

[English](README.md) · [Evidencia (2)](#probada-en-local) · [Arquitectura](#arquitectura) · [Pruébala](#pruébala) · [Alcance](#alcance) · [Contacto](#contacto)

</div>

## Probada en local

El **simulador en memoria** detectó una tarea duplicada y rechazó una de otro cliente.

26 dic 2026 · Windows · Python 3.10.11 · Código base [`5dc27fd`](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/5dc27fd3a8248068d93cfc2044144a65c4bcb59e)

<p><a href="assets/local-test/01-tareas-repetidas-y-validacion.png">
  <picture>
    <source media="(max-width: 700px)" srcset="assets/evidence-mobile-es.svg">
    <img src="assets/evidence-es.svg" width="100%" alt="Resumen de la prueba · SIMULACIÓN LOCAL · 4 casos simulados. Primera solicitud eligible. Reintento duplicate. Otro cliente owner_mismatch. Cliente inactivo inactive_tenant.">
  </picture>
</a></p>

[Captura original · 1280 × 610](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/01-tareas-repetidas-y-validacion.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-serverless-saas-platform) · [Registro de validación](VALIDATION.md#local-run-with-screenshots--2026-12-26)

<details>
<summary><b>Ver las 2 capturas originales</b></summary>

**01 · Decisiones del simulador y validación del diseño**

[![PowerShell muestra cuatro decisiones del simulador y la validación de 82 archivos y 14 diagramas sin errores.](assets/local-test/01-tareas-repetidas-y-validacion.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/01-tareas-repetidas-y-validacion.png)

[PNG · 1280 × 610](assets/local-test/01-tareas-repetidas-y-validacion.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-serverless-saas-platform)

**02 · Pruebas locales de la revisión original**

[![Pruebas locales de la revisión original](assets/local-test/02-pruebas.png)](https://raw.githubusercontent.com/griffin-it-consulting/aws-serverless-saas-platform/main/assets/local-test/02-pruebas.png)

[PNG · 1280 × 610](assets/local-test/02-pruebas.png) · [Modo cine](https://griffin-it-consulting.github.io/?lang=es#evidence-serverless-saas-platform/2)

</details>

- **Cobertura** · Cuatro casos en memoria. La ejecución de referencia pasó 12 pruebas por sistema operativo. [CI](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51962236080)
- **Seguridad** · Secretos, código Python y vulnerabilidades conocidas en dependencias. [Análisis](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188177)

> **Límite de la prueba.** El aislamiento entre clientes en AWS queda pendiente de implementación y prueba. [Alcance](#alcance)

<details>
<summary><b>Resultados y condiciones de la prueba</b></summary>

**El simulador detectó el reintento y rechazó la tarea de otra empresa.** La primera solicitud obtuvo `eligible` y el reintento, `duplicate`. Los otros casos devolvieron `owner_mismatch` e `inactive_tenant`. La prueba validó reglas de diseño en Windows. El aislamiento entre clientes en AWS sigue pendiente de implementación y prueba.

| Qué se probó | Resultado |
| --- | --- |
| Una tarea llega por primera vez | Aceptada (`eligible`) |
| La misma tarea llega otra vez | Detectada como repetida (`duplicate`) |
| La tarea pertenece a otra empresa | Rechazada (`owner_mismatch`) |
| La empresa está inactiva | Rechazada (`inactive_tenant`) |
| Archivos del diseño | 82 revisados, 14 diagramas, sin errores |
| Pruebas automáticas de la captura original | 11 aprobadas |

Prueba local con datos ficticios. Los comandos para repetirla figuran en [Pruébala](#pruébala).

</details>

### Verificación en GitHub Actions

[Pruebas automatizadas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188265) · [Seguridad](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/52077188177) · [0839849](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/08398491f3e86a7675ecd3baa778ecfbda7a5351)

<details>
<summary><b>Ejecución de referencia y metodología</b></summary>

**GitHub Actions** · [Contrato de eventos y cuatro respuestas del simulador en Ubuntu y Windows](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51962236080) · [1c18078](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/commit/1c18078c4eb4ab66089a02fe5c60df022f4d7485)

**12 pruebas superadas por sistema operativo.** El simulador evaluó cuatro casos en memoria. No se desplegó la aplicación en AWS.

</details>

## Arquitectura

![Prueba local · contrato de eventos. Evento JSON → Python → Memoria local. Diseño AWS propuesto · sin desplegar. API Gateway → AWS Lambda → DynamoDB.](assets/architecture-es.svg)

**¿Qué ocurre tras reiniciar el proceso?** El ejemplo detecta duplicados dentro del proceso. Al reiniciarlo se pierde el historial. El aislamiento en AWS requiere una implementación con estado persistente.

**Próxima validación.** Repetir el evento tras un reinicio y comprobar una sola transición persistente. Verificar por separado que otra empresa no pueda leer el registro.

[Vista de arquitectura](assets/architecture-es.svg) · [Simulador](scripts/replay.py) · [Prueba de consola](tests/test_replay_console.py) · [Ver captura relacionada](assets/local-test/02-pruebas.png)

El diseño propone una página web entregada por CloudFront, inicio de sesión con Cognito y una API con funciones Lambda. Cada operación debe comprobar la empresa, el rol y el propietario del dato antes de llegar a DynamoDB.

[14 diagramas editables](architecture/diagrams/README.md) · [Decisiones de diseño](ARCHITECTURE-DECISIONS.md) · [Guía de arquitectura](docs/GUIA-ARQUITECTURA.es.md) · [Vista general](architecture/diagrams/high-level.png)

<details>
<summary><b>Detalles técnicos</b></summary>

- **Acceso.** Cognito con PKCE, tokens verificados y membresías guardadas en el servidor.
- **Datos.** Claves de DynamoDB por empresa, consultas acotadas y control de versiones.
- **Tareas.** Outbox transaccional, EventBridge, SQS y colas de errores separadas.
- **Aplicación prevista.** React, TypeScript y Python en Lambda.
- **Perfiles.** `starter` cubre la aplicación básica. `professional` agrega eventos y colas. `enterprise` agrega control por entorno. Son configuraciones del diseño: todavía no crean recursos.

[Especificación](architecture/ARCHITECTURE.md) · [Configuración](docs/CONFIGURATION.md) · [Operación](docs/OPERATIONS.md) · [AWS Well-Architected](docs/WELL-ARCHITECTED.md)

| Carpeta | Contenido |
| --- | --- |
| [architecture](architecture/) | Especificación, diagramas y modelo de amenazas |
| [contracts](contracts/) / [config](config/) | Formato de eventos y de configuración |
| [docs](docs/) | Datos, partes, operación y despliegue futuro |
| [scripts](scripts/) / [tests](tests/) | Validación, ejemplo y pruebas |

</details>

<details>
<summary><b>Problema, decisiones y entregables</b></summary>

## El problema

Vas a construir un software que usarán varias empresas a la vez. Antes de pagar el desarrollo, alguien tiene que responder:

- ¿Cómo se evita que una empresa vea los datos de otra?
- ¿Quién puede crear, leer, cambiar o borrar cada cosa?
- ¿Qué pasa si una tarea en segundo plano se ejecuta dos veces?
- ¿Qué partes hay que construir y en qué orden?

Encontrar estas dudas a mitad del desarrollo obliga a rehacer trabajo.

## Qué entrega esta demostración

Es el diseño de un software para varias empresas (SaaS) sobre servicios sin servidores de AWS, listo para revisar y discutir antes de programarlo.

**Es un diseño, no una aplicación.** No incluye el software, ni el código Terraform para crearlo en AWS. Lo que sí funciona hoy son las validaciones del diseño y un ejemplo de tareas repetidas.

| Pregunta | Qué puedes revisar |
| --- | --- |
| ¿Cómo se separan las empresas? | [Reglas de acceso](architecture/diagrams/authorization.svg) y [modelo de datos](docs/DATA-MODEL.md) por empresa |
| ¿Qué podría salir mal? | Un [modelo de amenazas](architecture/threat-model/README.md) |
| ¿Y si una tarea se repite? | Un ejemplo que detecta la repetición y rechaza la tarea de otra empresa |
| ¿Qué hay que construir? | [Cinco partes](docs/STACK-CONTRACTS.md) con sus límites y dependencias |
| ¿Cuánto costará? | Una [guía para calcularlo](COST-ESTIMATION.md) en tres escenarios de uso, todavía sin precios |

</details>

## Pruébala

Reproduce cuatro casos en memoria y valida los contratos del diseño en local. La simulación no usa recursos de AWS.

<details>
<summary><b>Reproducir la prueba local paso a paso</b></summary>

Todo esto se ejecuta en tu computador. Necesitas Git y Python 3.10 o posterior. No hace falta una cuenta de AWS y no se crea nada en AWS.

**Windows (PowerShell)**

```powershell
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe scripts/replay.py
.\.venv\Scripts\python.exe scripts/validate.py
```

**Linux (Bash)**

```bash
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python scripts/replay.py
.venv/bin/python scripts/validate.py
```

El primer ejemplo envía la misma tarea ficticia en cuatro situaciones:

| Situación | Respuesta |
| --- | --- |
| Llega por primera vez | `eligible` (se puede procesar) |
| Llega otra vez | `duplicate` (repetida) |
| Pertenece a otra empresa | `owner_mismatch` (rechazada) |
| La empresa está inactiva | `inactive_tenant` (rechazada) |

El ejemplo trabaja en memoria. Un sistema real necesita guardar este control de forma duradera. `validate.py` comprueba los archivos y diagramas del diseño.

[Pruebas y paquete](QUICKSTART.md)

</details>

## Alcance

[Registro completo de validación](VALIDATION.md) · Cobertura, riesgos y comprobaciones pendientes

<details>
<summary><b>Cobertura, validaciones anteriores y limitaciones</b></summary>

**Esto es una demostración con datos ficticios.** Las empresas, tareas y configuraciones son ejemplos. No provienen de un cliente y este repositorio no presenta resultados de clientes.

**Qué se validó.** El 25 de diciembre de 2026, GitHub Actions aprobó [11 pruebas de contratos y repetición, la validación del diseño y el empaquetado](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880065), en Linux y Windows. El [análisis de seguridad](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/runs/51781880163) no encontró secretos ni vulnerabilidades en las dependencias. Las mismas comprobaciones se ejecutan en cada cambio.

**Qué falta construir**

- La página web, la API, las tareas en segundo plano y la base de datos.
- El código Terraform y los instaladores.
- Las pruebas que demuestren que una empresa no puede leer datos de otra.

**Qué no se ha desplegado ni probado en AWS.** Nada de este diseño se ha creado en una cuenta de AWS. El aislamiento entre empresas, la carga y la recuperación están descritos, pero no demostrados.

**Otros límites**

- Las empresas compartirían infraestructura y límites de servicio. Una con mucho uso puede afectar a las demás, y eso requiere pruebas de carga.
- El firewall web (WAF) y la recuperación de la base de datos a un momento anterior vienen desactivados en los perfiles.
- El análisis automático revisa solo los archivos del diseño. No puede demostrar la seguridad de una aplicación que aún no existe.

**Costos y seguridad.** Ejecutar los ejemplos no genera cargos de AWS. Construir y operar el sistema sí los generaría, y aún no hay una estimación en dólares. Una alerta de presupuesto avisa, pero no detiene el gasto. [Seguridad](SECURITY.md)

</details>

## Contacto

Describe una tarea e indica qué clientes pueden consultarla o reintentarla.

**[Solicitar una revisión](https://griffin-it-consulting.github.io/?lang=es#contacto)** · [Email](mailto:emanuelgm1998@gmail.com)

[Piloto propuesto](COMMERCIAL-BRIEF.es.md) · [Qué cubre](PRODUCT.md) · [Comparar soluciones](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md) · [Versión del diseño](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/releases/tag/architecture-v3)

**Licencia.** [Solo evaluación](LICENSE). Puedes leer el código y probarlo para evaluarlo. El uso comercial, el uso en producción y la redistribución requieren un acuerdo escrito con el autor. No es una licencia de código abierto.

Alcance, precio y soporte se acuerdan por separado. Este repositorio no incluye un servicio gestionado ni un acuerdo de nivel de servicio (SLA). El proyecto es independiente y no está afiliado a AWS ni avalado por AWS.

## Autor

**Emanuel G.Michea** · [GitHub](https://github.com/griffin-it-consulting) · [LinkedIn](https://www.linkedin.com/in/emanuel-g-michea-b6b202449/) · [Griffin IT Consulting](https://griffin-it-consulting.github.io/?lang=es)

<p>
<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" alt="" height="30" align="middle">&nbsp; AWS Certified Developer – Associate</a><br>
<a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" alt="" height="30" align="middle">&nbsp; CompTIA Security+ ce</a><br>
<a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/amd-rocm-associate.png" alt="" height="30" align="middle">&nbsp; AMD ROCm Certified Associate</a>
</p>

<p>
<a href="https://www.credly.com/users/emanuel-gonzalez-michea/badges/credly"><img src="assets/credly.png" alt="Credly by Pearson" height="17" align="middle"></a>
</p>

---

<div align="center">

[03 · Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md) &nbsp; → &nbsp; **04 / 07** &nbsp; → &nbsp; [05 · Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md)

</div>
