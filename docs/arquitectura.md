# Arquitectura técnica prevista

## Frontera
Módulo SUNAT → mecanismo de lanzamiento (pendiente) → cliente desktop de chat → puerto REST → adaptador HTTP → servicio autorizado de evaluación documental. No implementar servidor ni motor de IA en este repo; las operaciones aduaneras son servicios externos, sus respuestas son datos no confiables. Tkinter no se incrusta directamente como HTML en un módulo web; confirmar mecanismo de integración antes de CHAT-010.

## Capas y dependencias
~~~mermaid
flowchart TD
    START[Punto de composición] --> P[Presentation / Tkinter]
    START --> A[Application / casos de uso y puertos]
    START --> I[Infrastructure / adaptadores]
    P --> A
    A --> D[Domain / entidades y reglas del chat]
    I --> A
    I --> D
    I -. comunicación HTTP .-> API[API externa autorizada]
~~~

- presentation/components: ventana, controlador, lanzador, panel de mensajes, editor, prompts, adjuntos, estado, Markdown y descargas; widgets solo coordinan interacciones y muestran resultados.
- application/use_cases: orquestación del envío, conversación, adjuntos, descarga, configuración y estado. application/ports: contratos independientes de Tkinter/HTTP/IO.
- domain/entities: mensaje, conversación, adjunto, plantilla de prompt, respuesta/archivo descargable según necesidad. domain/services: validaciones puras propias del chat solo cuando aportan valor. No reglas aduaneras ni I/O.
- infrastructure/api: implementación de puerto, transporte HTTP, adaptación del contrato externo y errores. infrastructure/storage: lectura autorizada, temporales, descarga segura. infrastructure/config: configuración externa, no secretos. El punto de entrada ensambla componentes; presentation e infrastructure no se importan directamente. Dependencias hacia el interior.
- tests: pruebas focalizadas de lógica, puertos, integración con adaptador falso y límites; UI real validada en entorno con pantalla.

## Flujo previsto
1. Dirección abre el chat desde lanzador; inicialmente prototipo autónomo.
2. Usuario escribe consulta, selecciona prompt editable y/o adjuntos; controlador presenta y deriva al caso de uso.
3. Caso de uso verifica invariantes y opera por puerto. Adaptador HTTP aplica contrato, configuración, límites y seguridad; llamada no bloqueante desde perspectiva de UI.
4. Respuesta tipada o error vuelve al caso de uso y controlador; actualización de widgets en hilo UI. Markdown seguro, sin ejecución de contenido. Descarga mediante autorización/acción explícita y almacenamiento seguro.
5. Estados y aislamiento por conversación; cancelación de espera local no garantiza cancelación servidor. No persistir datos sensibles por defecto.

## Evolución
Main inicial tiene únicamente carpetas y marcadores. CHAT-001 prepara punto de entrada; CHAT-002 maqueta completa sin API; CHAT-003–004 núcleo y adaptador simulado claramente identificado; CHAT-005–008 adaptadores y formatos reales solo con contrato. CHAT-009 robustez; CHAT-010 integración; CHAT-011 aceptación. No se crean módulos vacíos por completar una taxonomía. Nombres detallados, contratos y guías de ejecución se fijan conforme al desarrollo. No se afirma que el diagrama represente código existente.
