# Guía de arquitectura

CloudFront entrega el frontend desde S3 privado y dirige las rutas de API a API Gateway. Cognito autentica al usuario mediante Authorization Code con PKCE. El backend verifica membresía, estado del tenant, rol y propiedad del recurso en cada operación.

El modelo Pool comparte infraestructura y utiliza claves de DynamoDB delimitadas por tenant. Las consultas tienen límites de página y validan la clave de continuación. Las escrituras sensibles requieren comprobaciones transaccionales. El directorio de tenants de un usuario sirve para descubrimiento y exige revalidación de membresía antes del acceso.

Professional y Enterprise incorporan un outbox transaccional, EventBridge, SQS y un worker idempotente. La DLQ de entrega de EventBridge y la DLQ de procesamiento de SQS cubren fallos diferentes. Los eventos se validan contra el trabajo persistido y su contexto de tenant.

Los cinco stacks separan bootstrap, seguridad compartida, identidad/datos, aplicación y entrega frontend. La configuración de callbacks se finaliza con el dominio real. La aprobación futura vincula cuenta, región, entorno y hashes de configuración, artefactos y plan.

Esta edición publica el diseño y sus contratos. Terraform, aplicación, CLI de producto, instaladores y pruebas funcionales permanecen pendientes. Los diagramas indican el diseño propuesto. Consulte [VALIDATION.md](../VALIDATION.md#not-implemented) para distinguir los entregables existentes de la aceptación futura.
