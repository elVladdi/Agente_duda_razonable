# Estado del proyecto

Actualización: 2026-12-23, Coordinación.

- Base inicial main: 6cfd6eb18cca8659520f113baa5d2f1c315de9c3; 13 directorios técnicos, 13 .gitkeep vacíos; README preexistente. Sin código.
- GOV-001: Dirección indicó proceder con la preparación de la gobernanza y planificación; ordenó mantenerla fuera del entregable final y conservarla en la rama gov/GOV-001-inicializacion. PR #1 cerrada sin fusión. La rama de gobierno es permanente. GOV-001 aprobado y cerrado documentalmente por Dirección el 2026-12-23, sobre 067dd365b3b7d182069f091451c7b8958d8092b2; aprobación registrada en agents/tasks/GOV-001/approval.md. No procede fusión con main ni se confirman decisiones institucionales pendientes.
- CHAT-001: **entregado y pendiente de auditoría independiente de Copilot**. PR #2 abierta, candidato 789983dde8c3f6fc11281f145df6a13d9fb8d149 sobre base 6cfd6eb18cca8659520f113baa5d2f1c315de9c3, cuatro rutas técnicas nuevas, README y 13 .gitkeep intactos; sin gobierno en rama técnica. Entrega documental 7295c124da6eb282b71e10a19ddae8d2d9ed4f72. CI 51393709280/job 158794686890, Windows AMD64 CPython 3.11.9, 3/3 pruebas y arranque 0 con Tk 8.6 importable, checkout exacto corroborado por Coordinación. Desarrollo reporta 3/3 en Linux 3.11.18/3.13.18, arranque 1 sin Tkinter; no se repitió. Sin validar GUI, F5, equipo objetivo ni desconexión. Claude Code ejecutor real, ratificado por Dirección; Codex y Claude Code autorizados para tareas futuras según asignación (ADR-011). Revisión y encargo de auditoría registrados en agents/tasks/CHAT-001/.
- CHAT-002–011: propuestas pendientes.
- Entorno de referencia propuesto: Python 3.11, Windows x64, Tkinter y biblioteca estándar; verificar en equipo objetivo. No se afirma instalación ni ejecución offline.
- Pendientes de decisión: mecanismo de integración del módulo SUNAT (lanzamiento cliente desktop u otro), contrato REST/autenticación/adjuntos, contexto de sesión/expediente, persistencia, límites y diseño visual definitivo.
- Pruebas y CI iniciales acreditadas para CHAT-001; no hay comunicación API ni uso de datos reales. No se afirma conformidad técnica definitiva ni aprobación de fusión.

Siguiente acción: Copilot audita exclusivamente CHAT-001 según agents/tasks/CHAT-001/audit-prompt.md; reutilizar evidencia CI. Mantener PR #2 abierta, no fusionar, no iniciar CHAT-002. Confirmar en equipo de Dirección disponibilidad de Python/Tkinter antes de validar maqueta futura; versión objetivo exacta pendiente.
