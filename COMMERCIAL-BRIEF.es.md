# Serverless SaaS Architecture — ficha comercial

[English](COMMERCIAL-BRIEF.md) · [Documentación técnica](README.es.md) · [Selector de soluciones](https://github.com/griffin-it-consulting/griffin-it-consulting/blob/main/SOLUTIONS.es.md)

## Cuándo conviene empezar aquí

Un fundador SaaS o responsable de ingeniería necesita acordar acceso por tenant, propiedad de datos y comportamiento asíncrono antes de encargar la implementación. La entrega disponible es un paquete de arquitectura: especificaciones, catorce diagramas editables, cinco contratos de stack, ejemplos de configuración y validación local.

La aplicación, los recursos Terraform y la CLI del producto no están implementados. Una aplicación lista para desplegar requiere un alcance de implementación separado.

## Una evaluación arquitectónica acotada

Selecciona un objeto de negocio y un trabajo asíncrono. Aporta el modelo de tenants, roles de membresía, ciclo de datos, carga esperada y requisitos de recuperación. Revisa quién puede crear, leer, modificar y eliminar el objeto; después recorre publicación, procesamiento, reintentos y recuperación del trabajo.

| Actividad de revisión | Evidencia a producir en el servicio |
| --- | --- |
| Mapear roles y propiedad de recursos | Matriz de acceso con casos de rechazo entre tenants |
| Asignar un propietario a cada recurso | Dependencias y decisiones de propiedad del estado |
| Recorrer el trabajo asíncrono | Contrato de evento, regla de idempotencia y responsables de recuperación |
| Ejecutar las verificaciones de arquitectura | Resultados de validación y preguntas de diseño pendientes |
| Definir la construcción | Backlog priorizado y plan de aceptación de la aplicación |

Son entregables propuestos para acordar con el comprador; no documentos personalizados ya incluidos en el repositorio.

## Aceptación y transferencia

La evidencia registrada cubre 11 pruebas de contratos y repetición, validación arquitectónica y empaquetado reproducible. Comienza por el [inicio rápido](QUICKSTART.md) y revisa el [informe de validación](VALIDATION.md).

El servicio de arquitectura concluye cuando el comprador acepta la matriz de acceso, las decisiones de propiedad, los supuestos abiertos y el plan de implementación. La aceptación futura del software requiere además pruebas ejecutables de autorización y aislamiento, despliegue, carga y recuperación. La validez del diseño no demuestra esas propiedades en ejecución.

## Alcance comercial

La propuesta debe identificar revisor, responsables de decisión, escenario, rondas de revisión y artefactos de transferencia. Implementación, servicios AWS, licencia y soporte operativo son partidas separadas. El acceso público no concede derechos de uso comercial o redistribución; revisa el [estado de licencia](LICENSE). No se incluye servicio administrado ni SLA.

## Definir una revisión

[Contacta a Emanuel Gonzalez Michea](https://www.linkedin.com/in/emanuel-gonzalez-michea/) con el flujo de tu producto, modelo de tenants, arquitectura actual y decisiones que bloquean la implementación. Comparte esquemas representativos sin datos de clientes ni secretos.
