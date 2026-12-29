# Primer corte: Lambda, DynamoDB y Terraform

Una parte pequeña y funcional del diseño: crear, listar y leer recursos que pertenecen a un cliente. **Nunca se ha desplegado.** Está probada sin conexión. [English version](README.md)

```mermaid
flowchart LR
    U["Usuario"] -. JWT .-> A["HTTP API"]
    A -.-> L["Lambda"]
    L -. "1. Solo la partición USER#" .-> D[("DynamoDB")]
    L -. "2. Sesión etiquetada con el cliente" .-> R["Rol de datos"]
    R -. "Partición TENANT# de ese cliente" .-> D
```

## Por qué dos capas

1. La función lee la membresía de quien llama. El token solo dice quién es la persona, nunca qué cliente puede usar.
2. La función no puede leer datos de clientes con su propio rol. Pide credenciales etiquetadas con un cliente, e IAM compara esa etiqueta con la clave de partición de DynamoDB. Un error en la primera comprobación no abre otra partición.

La segunda capa cuesta una llamada adicional a STS por solicitud. Guardar esas credenciales por cliente es una mejora posterior, con su propia prueba de aislamiento.

## Cómo probarlo

```sh
python -m unittest discover -s first-slice/tests -v
terraform -chdir=first-slice/terraform init -backend=false
terraform -chdir=first-slice/terraform test
```

Las pruebas de Python usan un DynamoDB en memoria que aplica la misma regla de partición que la política de IAM. Las de Terraform comprueban que la política contiene esa regla. Ninguna demuestra cómo la evalúa AWS.

Análisis estático con Checkov 3.2.495: 42 controles pasan y 11 quedan abiertos. Son claves de cifrado propias, un año de registros, firma de código, cola de errores, VPC, X-Ray y concurrencia reservada. No hacen falta para probar el aislamiento y deben decidirse antes de producción.

## Pendiente en AWS

- [ ] Entrar con dos usuarios de Cognito de clientes distintos y repetir los casos de aislamiento.
- [ ] Usar las credenciales etiquetadas directamente contra otra partición y confirmar `AccessDeniedException`.
- [ ] Medir latencia y costo, incluida la llamada a STS.
- [ ] Agregar una forma de crear clientes y membresías. Hoy un administrador debe escribir esos registros.

Este corte usa estado local de Terraform. Configura un backend remoto protegido antes de compartirlo.
