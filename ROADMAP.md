# Hoja de ruta incremental (propuesta)

Objetivo: frontend independiente del servicio de evaluación documental, con entregas ejecutables en equipo de Dirección. No se establecen fechas ni compromisos de integración institucional hasta confirmar contrato y entorno.

| Tramo | Tareas | Hito |
|---|---|---|
| Gobierno | GOV-001 | Alcance, roles, arquitectura, requisitos y backlog aprobados en rama permanente de gobierno, sin fusión a main |
| Fundamentos | CHAT-001 | Punto de entrada reproducible, pruebas iniciales |
| Maqueta | CHAT-002 | Lanzador/ícono y maqueta visual completa en Tkinter; validación visual temprana |
| Comportamiento independiente | CHAT-003–004 | Núcleo desacoplado y prototipo interactivo con prompts y respuestas simuladas identificadas |
| Conexión | CHAT-005 | Cliente REST no bloqueante contra contrato autorizado; integración real solo si servicio/entorno autorizados |
| Adjuntos y respuestas | CHAT-006–008 | Envío de documentos, Markdown seguro, recepción/descarga |
| Robustez | CHAT-009 | Manejo de errores, límites, seguridad y regresiones |
| Integración y cierre | CHAT-010–011 | Mecanismo de lanzamiento institucional, aceptación y entrega |

Cada tarea requiere autorización, evidencia y revisión independiente; desarrollo incremental, no autorización global. ¿Qué desbloquea integración? Contrato REST, mecanismo de lanzamiento del módulo SUNAT, entorno operativo, autorización de datos, límites y política de persistencia. Si no existe contrato, la maqueta y pruebas con adaptador simulado pueden avanzar; no implementar servidor ni inventar contrato institucional. Seguridad desde el inicio, no solo CHAT-009.
