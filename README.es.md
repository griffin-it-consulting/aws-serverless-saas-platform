<div align="center">

<a href="https://github.com/griffin-it-consulting"><img src="assets/banner.es.png" alt="AWS Serverless SaaS Platform" width="100%"></a>

# AWS Serverless SaaS Platform

**Define los límites entre clientes y prueba los reintentos antes de construir la aplicación SaaS.**

[![Estado de las pruebas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

Serie de arquitectura AWS 04/07 &nbsp;·&nbsp; Edición de arquitectura V3 &nbsp;·&nbsp; Plataforma objetivo 1.0.0 &nbsp;·&nbsp; [English](README.md)

[Arquitectura](#arquitectura) &nbsp;·&nbsp; [Inicio rápido](#inicio-rápido) &nbsp;·&nbsp; [Validación](#seguridad-y-validación) &nbsp;·&nbsp; [Consultas comerciales](#entrega-y-consultas-comerciales)

</div>

Arquitectura SaaS serverless para APIs autenticadas, espacios de trabajo por tenant y procesamiento asíncrono en la cuenta AWS del comprador. Cinco contratos de stack separan infraestructura compartida, identidad, datos, servicios y entrega web.

**Estado de entrega:** especificación, diagramas editables, contratos y herramientas de validación local. Los recursos Terraform, la aplicación y la CLI del producto permanecen pendientes. [Estado de implementación](IMPLEMENTATION-STATUS.md)

## Arquitectura

![Arquitectura AWS con frontend privado, API autenticada y datos por tenant](architecture/diagrams/high-level.png)

El diseño propone CloudFront con S3 privado mediante OAC y enrutamiento de API a API Gateway. Cognito emite tokens mediante un flujo separado. Los handlers Lambda deberán verificar membresía, rol y propiedad antes de acceder a DynamoDB. Los perfiles con eventos incorporan EventBridge, SQS, workers y colas de errores.

[14 diagramas editables](architecture/diagrams/README.md) · [Decisiones](ARCHITECTURE-DECISIONS.md) · [Modelo de amenazas](architecture/threat-model/README.md)

## Inicio rápido

Con Python 3.10 o posterior, desde la raíz del repositorio:

**PowerShell**

```powershell
python .\scripts\validate.py
python .\scripts\package.py
```

**Bash**

```bash
python3 scripts/validate.py
python3 scripts/package.py
```

Los comandos validan archivos y generan el ZIP de arquitectura con manifiesto y checksum. No despliegan infraestructura. Ambos se ejecutan en Linux y Windows en cada comprobación.

[Inicio rápido y pruebas de contratos](QUICKSTART.md) · [Compatibilidad](COMPATIBILITY.md) · [Diseño de despliegue futuro](docs/DEPLOYMENT.md)

## Valor para el negocio

Para fundadores SaaS, responsables de ingeniería y consultores que definen el producto antes de implementarlo. La entrega permite revisar límites de acceso, propiedad de datos y comportamiento asíncrono como parte del alcance de construcción.

| Necesidad | Mecanismo incluido | Utilidad para el equipo |
| --- | --- | --- |
| Definir acceso por tenant | Contratos de membresía, autorización y datos | Acordar reglas que el código y sus pruebas deberán cumplir. |
| Separar responsabilidades | Cinco contratos de stack y decisiones documentadas | Identificar dependencias, estados y responsables. |
| Diseñar procesamiento y recuperación | Especificaciones de outbox, colas e idempotencia | Preparar la implementación de workers y su aceptación operativa. |

**Resultado de una evaluación:** un escenario de tenant trazado desde identidad hasta datos y trabajos asíncronos, una lista de decisiones pendientes y criterios para contratar la implementación. Esta edición entrega el diseño; no contiene aplicación SaaS ni recursos Terraform desplegables.

[Ficha comercial y evaluación](COMMERCIAL-BRIEF.es.md) · [Elegir otra solución](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

### ¿Qué ocurre si un trabajo llega dos veces?

El ejemplo devuelve `eligible` en la primera entrega y `duplicate` al repetirla. Si el cliente no coincide, devuelve `owner_mismatch`. El ejercicio compara un evento sintético con los datos del trabajo en memoria. En producción aún se necesita procesamiento atómico y persistente.

**Prueba local** · Python 3.10+ con [requirements-test.txt](requirements-test.txt) · [Código](scripts/replay.py) · [Pruebas](tests/test_replay.py)

```sh
python scripts/replay.py
```

## Capacidades especificadas y perfiles

- Entrega privada, HTTPS, cabeceras de seguridad y caché autenticada desactivada.
- Cognito Authorization Code con PKCE, tokens verificados y membresías controladas por el backend.
- Claves DynamoDB por tenant, consultas acotadas, paginación validada y versiones optimistas.
- Outbox transaccional, rutas de eventos, procesamiento idempotente y recuperación separada de fallos.
- Roles Lambda independientes, versiones, alias, concurrencia, telemetría y contratos de despliegue.

La aplicación objetivo usa React/TypeScript/Vite y handlers Python. El diseño incluye inicio de sesión, selección de tenant, CRUD, administración de membresías y estado de trabajos. Son responsabilidades de implementación, no funcionalidades ejecutables de esta entrega.

| Perfil | Alcance definido | Uso previsto |
| --- | --- | --- |
| Starter | API autenticada, CRUD por tenant y frontend privado | Aplicación SaaS inicial. |
| Professional | Eventos, colas, workers y operación ampliada | Procesos asíncronos. |
| Enterprise | Núcleo compartido y gobierno por entorno | Varios entornos controlados. |

Los ejemplos parten en Development Mode con autorización y aislamiento requeridos. WAF y recuperación a un punto en el tiempo están desactivados por defecto. Dominios propios y claves KMS requieren selección explícita. La integración con otros proyectos está definida mediante contratos de propiedad.

[Configuración](docs/CONFIGURATION.md) · [Perfiles](docs/PROFILES.md) · [Datos](docs/DATA-MODEL.md) · [Stacks](docs/STACK-CONTRACTS.md) · [Costos](COST-ESTIMATION.md)

## Seguridad y validación

**En cada cambio:** GitHub Actions ejecuta 11 pruebas de contratos y reintentos, el validador de arquitectura y el empaquetado en Linux y Windows. [Ver los resultados](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

La arquitectura requiere identidad verificada, membresías canónicas y acceso por tenant en cada operación. Distingue administración de plataforma y de tenant. El origen API conserva autenticación y límites propios; la cobertura del WAF opcional se documenta explícitamente.

El registro local incluye **ocho pruebas de contratos aprobadas**, repetidas tras extraer el paquete en un entorno virtual nuevo, y **cero errores** de validación de arquitectura. El manifiesto coincidió con los hashes y dos ZIP equivalentes produjeron el mismo SHA-256.

Estos resultados validan documentos y esquemas. Quedan pendientes aislamiento real de aplicación, Terraform, escáneres, carga, recuperación e integración AWS. El modelo de costos contiene escenarios y metodología; precios regionales y estimaciones numéricas necesitan verificación.

[Validación](VALIDATION.md) · [Informe de ingeniería](FINAL-ENGINEERING-REPORT.md) · [Seguridad](SECURITY.md) · [Operación](docs/OPERATIONS.md) · [AWS Well-Architected](docs/WELL-ARCHITECTED.md)

## Mapa del repositorio

<details>
<summary><b>Ver las carpetas</b></summary>

| Ruta | Contenido |
| --- | --- |
| [architecture](architecture/) | Especificación, diagramas y amenazas |
| [config](config/) / [profiles](profiles/) | Esquema y contratos de configuración |
| [contracts](contracts/) | Esquema versionado de eventos |
| [docs](docs/) | Datos, stacks y operación prevista |
| [scripts](scripts/) / [tests](tests/) | Validación, empaquetado y contratos |

</details>

## Entrega y consultas comerciales

[Descargar Architecture V3](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/releases/tag/architecture-v3) · [Estado de entrega](IMPLEMENTATION-STATUS.md) · [Alcance comercial](PRODUCT.md) · [Licencia](LICENSE)

Para definir un proyecto, [contacta a Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) e indica el uso previsto, tu entorno actual y los criterios de aceptación. Licencia, implementación, precio y soporte se acuerdan por separado. El repositorio no incluye un servicio gestionado ni un SLA.

<details>
<summary><b>Qué incluye y qué falta acordar</b></summary>

Architecture V3 es un paquete de arquitectura y planificación. Puede sustentar una revisión de diseño o una futura implementación con licencia y alcance acordados.

| Incluido | Implementación adicional |
| --- | --- |
| Especificación, 14 diagramas y decisiones | Recursos Terraform y automatización de despliegue |
| Contratos de identidad, tenants, datos y eventos | Frontend, API, workers y CLI |
| Esquemas, perfiles y ocho pruebas de contratos | Autorización real, aislamiento, carga y recuperación |
| Diseño operativo, metodología de costos y ZIP | AWS, estimaciones verificadas y aceptación de producción |

**Ruta de evaluación:** revisar tenants y stacks → validar el paquete → acordar requisitos de aplicación → definir hitos de implementación y pruebas de aceptación.

El ZIP incluye manifiesto SHA-256 y checksum externo. Cada release conserva su versión fija. La versión objetivo 1.0.0 corresponde a la plataforma prevista, todavía no completada. Los derechos de uso y redistribución requieren licencia aprobada por el propietario.

</details>

## Autor y credenciales

**Emanuel González Michea** &nbsp;·&nbsp; [GitHub](https://github.com/griffin-it-consulting) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/emanuel-gonzalez-michea/)

<a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/aws-developer.png" height="40" alt="AWS Certified Developer – Associate" title="AWS Certified Developer – Associate"></a> &nbsp; <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/security-plus.png" height="40" alt="CompTIA Security+ ce" title="CompTIA Security+ ce"></a>

<div align="center">

← [03 Container Platform](https://github.com/griffin-it-consulting/aws-container-platform/blob/main/README.es.md) &nbsp;·&nbsp; [Toda la serie](https://github.com/griffin-it-consulting#serie-de-arquitectura-aws) &nbsp;·&nbsp; [05 Cloud Security & CSPM](https://github.com/griffin-it-consulting/aws-cloud-security-platform/blob/main/README.es.md) →

</div>
