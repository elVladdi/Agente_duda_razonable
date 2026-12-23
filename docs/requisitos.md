# Requerimientos funcionales y no funcionales (propuesta para validación)

Alcance exclusivo: cliente de chat del módulo SUNAT de Duda Razonable, inicialmente Tkinter, sin backend de IA.

| ID | Requisito funcional | Criterio visible |
|---|---|---|
| RF-01 | Lanzar y abrir chat desde ícono | Ventana visible, operación de cierre/reapertura definida |
| RF-02 | Presentar conversación | Mensajes usuario/asistente ordenados, nueva conversación |
| RF-03 | Introducir y enviar consulta | Caja editable, envío explícito, impedir envío vacío sin adjuntos según contrato |
| RF-04 | Prompts predefinidos | Botones cargan texto editable por defecto; catálogo y envío directo si Dirección lo aprueba |
| RF-05 | Comunicar por API REST | Puerto sustituible, solicitud/respuesta según contrato aprobado y diagnóstico |
| RF-06 | Seleccionar y retirar archivos | Mostrar nombres y estado antes de enviar, controlar selección |
| RF-07 | Enviar archivos seleccionados | Transferir los adjuntos previstos, sin truncar ni enviar otros archivos |
| RF-08 | Mostrar respuesta texto/Markdown | Mostrar formato seguro y texto legible; alcance Markdown a validar |
| RF-09 | Recibir y descargar adjuntos de respuesta | Identificar archivo disponible; usuario selecciona destino y confirma sobrescritura, si se permite |
| RF-10 | Informar estado de la operación y errores | Diferenciar pendiente, en curso, respuesta, error; cancelar espera sin prometer cancelar backend |
| RF-11 | Gestionar contexto de conversación | Nueva conversación/limpieza sin mezclar respuestas; identidad de sesión/expediente según contrato |

| ID | Requisito no funcional |
|---|---|
| RNF-01 | Clean Architecture y puertos/adaptadores, independencia de interfaz y transporte |
| RNF-02 | UI no bloqueante durante solicitudes; actualizaciones UI en hilo propio, estados coherentes |
| RNF-03 | Protección de datos, archivos y credenciales, límites, destinos autorizados, diagnóstico sin contenido sensible |
| RNF-04 | Configuración externa, contrato versionado y mecanismo de integración autorizado; sin dependencia de Internet público en prototipo |
| RNF-05 | Mantenibilidad VMG, pruebas reproducibles, instalación/arranque verificables del entorno objetivo |

No son RF del RIN institucional; son propuestas de coordinación derivadas de requisitos comunicados. El diseño final, prompts, autenticación, sesión, endpoints, formatos y límites se validan por Dirección. Sin contrato no implementar backend ni asumir endpoint. Historial temporal por defecto hasta decisión.
