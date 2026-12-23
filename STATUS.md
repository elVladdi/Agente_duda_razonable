# Estado del proyecto

Actualización: 2026-12-23, Coordinación.

- Base inicial main: 6cfd6eb18cca8659520f113baa5d2f1c315de9c3; 13 directorios técnicos, 13 .gitkeep vacíos; README preexistente. Sin código.
- GOV-001: Dirección indicó proceder con la preparación de la gobernanza y planificación; ordenó mantenerla fuera del entregable final y conservarla en la rama gov/GOV-001-inicializacion. PR #1 cerrada sin fusión. La rama de gobierno es permanente; aprobación de su contenido y autorización de CHAT-001 pendientes. No se declara aprobación de criterios no confirmados.
- CHAT-001: prompt preparado en gobierno; pendiente de aprobación de GOV-001 en su propia rama y autorización explícita. No se ha iniciado desarrollo.
- CHAT-002–011: propuestas pendientes.
- Entorno de referencia propuesto: Python 3.11, Windows x64, Tkinter y biblioteca estándar; verificar en equipo objetivo. No se afirma instalación ni ejecución offline.
- Pendientes de decisión: mecanismo de integración del módulo SUNAT (lanzamiento cliente desktop u otro), contrato REST/autenticación/adjuntos, contexto de sesión/expediente, persistencia, límites y diseño visual definitivo.
- No se han ejecutado pruebas, no hay CI implementada, no se ha conectado API ni usado datos reales.

Siguiente acción: Dirección aprueba GOV-001 en la rama permanente de gobierno y autoriza encargo CHAT-001 a Codex. La rama técnica partirá de main; nunca fusionar la rama de gobierno. No iniciar CHAT-002 ni cambios de backend.
