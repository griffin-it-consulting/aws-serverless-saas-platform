# AWS Serverless SaaS — piloto propuesto

[English](COMMERCIAL-BRIEF.md) · [Ver la demostración](README.es.md) · [Comparar las demostraciones AWS](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

Para quienes van a construir un software que usarán varias empresas y quieren cerrar el diseño antes de programar.

## Qué decides con el piloto

**¿Cómo se separan los datos de cada empresa, y qué hay que construir primero?**

1. Elegimos un tipo de dato y una tarea en segundo plano.
2. Definimos quién puede crear, ver, cambiar y borrar ese dato.
3. Recorremos la tarea: qué pasa si falla, si se repite o si es de otra empresa.
4. Ordenamos el trabajo de construcción por etapas.

## Qué recibes

| Entregable | Está completo cuando |
| --- | --- |
| Tabla de permisos | Incluye los casos que deben rechazarse entre empresas |
| Lista de decisiones | Cada una tiene un responsable o una fecha para resolverla |
| Plan de construcción | Cada etapa indica cómo se comprobará que está terminada |

Son entregables propuestos. El alcance final, el precio y los plazos se acuerdan por escrito antes de empezar.

## Qué necesito de ti

- Una descripción del producto y de quién lo usará.
- Los datos que guardará, sin ejemplos reales.
- Cuántas empresas esperas y con qué uso.

No envíes contraseñas, claves de acceso ni datos de clientes. Tú conservas el control de tus cuentas y autorizas cada cambio.

## Qué está probado y qué no

Las reglas del diseño y el ejemplo de tareas repetidas pasan 11 pruebas en GitHub Actions, en Linux y Windows. **Es un diseño: la aplicación y su infraestructura no están construidas.** El aislamiento entre empresas está descrito, pero no demostrado. [Registro de validación](VALIDATION.md)

## Qué queda fuera

La programación de la aplicación, el código Terraform y el despliegue en AWS. Son un proyecto aparte.

El piloto no garantiza ahorros ni el cumplimiento de una norma, y no incluye soporte continuo ni un acuerdo de nivel de servicio (SLA). Los cargos de AWS y de otros proveedores son del dueño de la cuenta. El uso comercial del código requiere un acuerdo aparte.

## Siguiente paso

[Contacta a Emanuel González Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) e indica quién usará el sistema, qué datos guardará y cuántas empresas esperas.
