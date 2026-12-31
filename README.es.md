<img src="assets/banner.es.png" alt="Griffin IT Consulting™ · SERIE AWS 04 / 07 · Serverless SaaS · Aislamiento de clientes · Pruebas locales · Emanuel G. Michea" width="100%">

# Diseño serverless para varios clientes, con un primer corte en código

[English](README.md) · [![Pruebas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

**Estado: diseño. Nunca se ha desplegado en AWS.**

- **Problema:** en un software compartido por varias empresas, un error no debe mostrar los datos de una a otra.
- **Qué construí:** el diseño completo y una primera parte en código que crea, lista y lee datos separados por cliente.
- **Tecnologías:** Lambda, DynamoDB, API Gateway, Cognito, IAM, Terraform y Python.
- **Resultado:** 8 pruebas de aislamiento y 3 de Terraform superadas, todas sin conexión a AWS.
- **Límite:** las pruebas usan un DynamoDB simulado. Falta confirmar que AWS aplica igual la regla de acceso.

<a id="arquitectura"></a>

## Qué existe y qué es diseño

![La API usa una identidad verificada, una consulta de membresía y una sesión etiquetada para limitar DynamoDB a una empresa. Las pruebas simulan los servicios.](assets/architecture-es.svg)

Los dos símbolos de DynamoDB representan una sola tabla. La función verifica la membresía antes de solicitar una sesión etiquetada para esa empresa. Falta comprobar la política de IAM en AWS.

[Ampliar diagrama](assets/architecture-es.svg) · [Detalle técnico](architecture/diagrams/README.md) · [Implementación](first-slice/app/handler.py) · [AWS Architecture Icons](https://aws.amazon.com/architecture/icons/)

Los [cinco contratos de infraestructura](docs/STACK-CONTRACTS.md) describen el diseño completo. [Ejecuta las pruebas de aislamiento](first-slice/README.es.md).

## Pruébalo

Con Python 3.10 o posterior, sin cuenta de AWS:

```bash
git clone https://github.com/griffin-it-consulting/aws-serverless-saas-platform.git
cd aws-serverless-saas-platform
python -m unittest discover -s first-slice/tests -v
```

Una de las pruebas intenta leer los datos de otro cliente y comprueba que recibe un rechazo. [Primer corte, paso a paso](first-slice/README.es.md)

<a id="probada-en-local"></a>

## Probada en local

[![Una tarea repetida se detecta y la de otro cliente se rechaza](assets/evidence-1920/01-tareas-repetidas-y-validacion.png)](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png)

[Full HD · 1920 × 1080](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png) · [Sin márgenes](assets/evidence-1920/01-tareas-repetidas-y-validacion.png) · [Original](assets/local-test/01-tareas-repetidas-y-validacion.png)

<details>
<summary>Ver las 2 capturas y sus resoluciones</summary>

Las ampliaciones conservan el contenido original. La versión Full HD añade márgenes para evitar recortes.

| Captura | Full HD | Sin márgenes | Original |
| --- | --- | --- | --- |
| 01 · Reintentos y aislamiento entre clientes | [Full HD](assets/evidence-full-hd/01-tareas-repetidas-y-validacion.png) | [1920 × 915](assets/evidence-1920/01-tareas-repetidas-y-validacion.png) | [Original](assets/local-test/01-tareas-repetidas-y-validacion.png) |
| 02 · Pruebas de contratos y reintentos | [Full HD](assets/evidence-full-hd/02-pruebas.png) | [1920 × 915](assets/evidence-1920/02-pruebas.png) | [Original](assets/local-test/02-pruebas.png) |

</details>

La captura es del 26 de diciembre de 2026 y muestra el simulador del diseño, anterior al primer corte: detecta una tarea repetida y rechaza la de otro cliente. [Registro](VALIDATION.md)

## Decisiones del aislamiento

**El token dice quién eres, no a qué cliente perteneces.** La función busca esa relación en la base de datos. Así, un dato enviado por el navegador no cambia el cliente.

**IAM también comprueba el cliente.** La función pide una credencial temporal marcada con un cliente, limitada a sus datos. Si la primera comprobación tiene un error, la segunda sigue en pie.

**Una sola tabla para todos.** Es más simple de operar que una tabla por cliente. A cambio, el aislamiento depende de la clave de cada registro, y por eso tiene sus propias pruebas.

## Antes de llamarlo producto

1. Desplegar el primer corte y repetir las pruebas con dos usuarios reales de Cognito.
2. Medir la latencia y el costo de pedir una credencial en cada solicitud.
3. Agregar el alta de clientes. Hoy esos registros se escriben a mano.
4. Resolver los [11 hallazgos de Checkov](first-slice/README.es.md) que siguen abiertos.

[Detalle del diseño](docs/DETALLES.es.md) · [Modelo de datos](docs/DATA-MODEL.md) · [Amenazas](architecture/threat-model/README.md) · [Decisiones](ARCHITECTURE-DECISIONS.md)

[Licencia de evaluación](LICENSE)

---

<a name="credenciales"></a>
<p>
  <strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; <sub>Cloud Engineer</sub><br>
  <sub>
    <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543"><img src="assets/credentials/aws-developer-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AWS Certified Developer – Associate</a><br>
    <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce"><img src="assets/credentials/comptia-security-plus.png" height="30" width="30" align="middle" alt="">&nbsp;CompTIA Security+ ce</a><br>
    <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6"><img src="assets/credentials/amd-rocm-associate.png" height="30" width="30" align="middle" alt="">&nbsp;AMD ROCm Certified Associate</a>
  </sub>
</p>
<p>
  <sub><a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/"><img src="assets/credentials/linkedin.svg" height="22" width="22" align="middle" alt="">&nbsp;LinkedIn</a>&nbsp;&nbsp;&nbsp;<a href="mailto:emanuelgm1998@gmail.com"><img src="assets/credentials/email.svg" height="19" width="19" align="middle" alt="">&nbsp;Correo</a></sub>
</p>
