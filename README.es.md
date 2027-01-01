<img src="assets/banner.es.png" alt="Griffin IT Consulting™ · SERIE AWS 04 / 07 · Serverless SaaS · Aislamiento de clientes · Pruebas locales · Emanuel G. Michea" width="100%">

# Diseño serverless para varios clientes, con un primer corte en código

[English](README.md) · **Español** · [Portafolio AWS](https://griffin-it-consulting.github.io/?lang=es#projects) · [![Pruebas](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/griffin-it-consulting/aws-serverless-saas-platform/actions/workflows/checks.yml)

**Estado: diseño. Nunca se ha desplegado en AWS.**

- **Problema:** en un software compartido por varias empresas, un error no debe mostrar los datos de una a otra.
- **Qué construí:** el diseño completo y una primera parte en código que crea, lista y lee datos separados por cliente.
- **Tecnologías:** Lambda, DynamoDB, API Gateway, Cognito, IAM, Terraform y Python.
- **Resultado:** 8 pruebas de aislamiento y 3 de Terraform superadas, todas sin conexión a AWS.
- **Límite:** las pruebas usan un DynamoDB simulado. Falta confirmar que AWS aplica igual la regla de acceso.

<a id="arquitectura"></a>

## Qué existe y qué es diseño

![La API usa una identidad verificada, una consulta de membresía y una sesión etiquetada para limitar DynamoDB a una empresa. Las pruebas simulan los servicios.](assets/architecture-es.svg)

**Aislamiento entre clientes.** Los dos símbolos de DynamoDB representan una sola tabla. Lambda comprueba la membresía activa antes de solicitar una sesión de STS etiquetada con el cliente. Esto añade una llamada por solicitud y permite que la [política de IAM](first-slice/terraform/main.tf) limite el acceso a la partición que corresponde a la etiqueta.

**Dos comprobaciones en AWS.** Las pruebas actuales usan servicios simulados. Con dos usuarios de Cognito, hay que verificar que la API devuelva 403 a quien no pertenece al cliente solicitado. Después, una lectura de datos del cliente B con una sesión válida del cliente A debe devolver `AccessDeniedException` en DynamoDB.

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

[![Una tarea repetida se detecta y la de otro cliente se rechaza](assets/evidence-1920/01-tareas-repetidas-y-validacion.png)](assets/evidence-1920/01-tareas-repetidas-y-validacion.png)

<details>
<summary>Ver las 2 capturas · 1920 px</summary>

1. [Reintentos y aislamiento entre clientes](assets/evidence-1920/01-tareas-repetidas-y-validacion.png)
2. [Pruebas de contratos y reintentos](assets/evidence-1920/02-pruebas.png)

</details>

La captura es del 26 de diciembre de 2026 y muestra el simulador del diseño, anterior al primer corte: detecta una tarea repetida y rechaza la de otro cliente. [Registro](VALIDATION.md)

## Decisiones del aislamiento

**El token dice quién eres, no a qué cliente perteneces.** La función busca esa relación en la base de datos. Así, un dato enviado por el navegador no cambia el cliente.

**Alcance de la sesión.** IAM compara la clave de partición con la etiqueta de la sesión. Lambda sigue siendo responsable de comprobar que el usuario pertenece al cliente antes de solicitar esa etiqueta.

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
<p align="center"><strong>Emanuel G. Michea</strong> &nbsp;·&nbsp; Ingeniero de nube</p>

<p align="center">
  <a href="https://www.credly.com/badges/c7b45e88-75bf-41cf-9637-da95e00c4543" title="AWS Certified Developer – Associate"><img src="assets/credentials/aws-developer-associate.png" width="46" align="middle" alt="AWS Certified Developer – Associate"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/896d0fff-96f8-4eb8-8428-bc3d9430b7ce" title="CompTIA Security+ ce"><img src="assets/credentials/comptia-security-plus.png" width="51" align="middle" alt="CompTIA Security+ ce"></a>
  &nbsp;&nbsp;
  <a href="https://www.credly.com/badges/f972389d-ac86-4ac6-8838-763461348dc6" title="AMD ROCm Certified Associate"><img src="assets/credentials/amd-rocm-associate.png" width="44" align="middle" alt="AMD ROCm Certified Associate"></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/emanuel-g-michea-b6b202449/" title="LinkedIn"><img src="assets/credentials/linkedin.svg" width="20" align="absmiddle" alt="">&nbsp;LinkedIn</a>
  &nbsp;&nbsp;&nbsp;
  <a href="mailto:emanuelgm1998@gmail.com" title="Correo"><img src="assets/credentials/email.svg" width="20" align="absmiddle" alt="">&nbsp;Correo</a>
</p>
