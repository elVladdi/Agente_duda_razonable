# Estado del proyecto

Actualización: 2026-12-23, Coordinación.

- Base inicial main: 6cfd6eb18cca8659520f113baa5d2f1c315de9c3; 13 directorios técnicos, 13 .gitkeep vacíos; README preexistente. Sin código.
- GOV-001: Dirección indicó proceder con la preparación de la gobernanza y planificación; ordenó mantenerla fuera del entregable final y conservarla en la rama gov/GOV-001-inicializacion. PR #1 cerrada sin fusión. La rama de gobierno es permanente. GOV-001 aprobado y cerrado documentalmente por Dirección el 2026-12-23, sobre 067dd365b3b7d182069f091451c7b8958d8092b2; aprobación registrada en agents/tasks/GOV-001/approval.md. No procede fusión con main ni se confirman decisiones institucionales pendientes.
- CHAT-001: autorizado para Codex el 2026-12-23; prompt en agents/tasks/CHAT-001/prompt.md de la rama de gobierno. Pendiente inicio por Desarrollo; sin código, pruebas ni PR técnica todavía.
- CHAT-002–011: propuestas pendientes.
- Entorno de referencia propuesto: Python 3.11, Windows x64, Tkinter y biblioteca estándar; verificar en equipo objetivo. No se afirma instalación ni ejecución offline.
- Pendientes de decisión: mecanismo de integración del módulo SUNAT (lanzamiento cliente desktop u otro), contrato REST/autenticación/adjuntos, contexto de sesión/expediente, persistencia, límites y diseño visual definitivo.
- No se han ejecutado pruebas, no hay CI implementada, no se ha conectado API ni usado datos reales.

Siguiente acción: Codex ejecuta exclusivamente CHAT-001 desde main, con su prompt en gobierno. No fusionar la rama de gobierno; no iniciar CHAT-002 ni cambios de backend.
