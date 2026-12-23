# Decisiones arquitectónicas

| ID | Decisión | Estado |
|---|---|---|
| ADR-001 | Este repositorio contiene exclusivamente frontend del chat y adaptadores cliente REST; motor y backend fuera del alcance | Directriz de Dirección |
| ADR-002 | Clean Architecture de cuatro capas; conservar directorios existentes, dependencia hacia el interior, composición en punto de entrada | Directriz de Dirección |
| ADR-003 | Python/Tkinter como objetivo de prototipo de escritorio; lanzamiento institucional exacto pendiente | Directriz técnica; integración pendiente |
| ADR-004 | ChatGPT coordinación, Codex desarrollo, GitHub Copilot auditor, Dirección VMG aprueba (ampliado por ADR-011) | Directriz de Dirección |
| ADR-005 | Aplicar protocolo con rama/PR, evidencia, auditoría, aprobación y estándar VMG del principal | Aprobado por Dirección el 2026-12-23; sin integración a main |
| ADR-006 | Maqueta visual revisable en CHAT-002 y prototipo interactivo simulado en CHAT-004; no esperar backend | Propuesta aceptada para planificación; detalle visual por aprobar |
| ADR-007 | Python 3.11/Windows x64 como referencia a verificar; preferir biblioteca estándar, ejecución inicial sin Internet, sin instalar dependencias no autorizadas | Propuesta |
| ADR-008 | Configuración externa, sin persistencia de conversaciones y archivos sensibles por defecto; API real solo a destino autorizado; validación real exclusivamente por Dirección | Propuesta/protección operativa |
| ADR-009 | Contrato institucional de API, autenticación, contexto, límites, cancelación, streaming y mecanismo de integración no se inventan | Pendiente de información autorizada |
| ADR-010 | Gobernanza, encargos, informes, decisiones y aprobación se mantienen exclusivamente en rama permanente gov/GOV-001-inicializacion; no se fusionan ni se incluyen en main/entregable final | Directriz expresa de Dirección, 2026-12-23 |
| ADR-011 | Ratificar a Claude Code como ejecutor real de CHAT-001 y autorizar a Codex o Claude Code para futuras tareas de desarrollo según asignación específica. Mantener Copilot auditor independiente y autorías reales. | Dirección: «Autorizo también a Claude Code para tareas futuras», 2026-12-23 |
| ADR-012 | Registrar auditor real de CHAT-001: ChatGPT en sesión de auditoría distinta por encargo directo de Dirección. Separación de desarrollo (Claude Code), coordinación y auditoría; no atribuir a Copilot. Excepción específica de CHAT-001, sin cambio permanente de rol ni aprobación de fusión. | Encargo directo y dictamen recibido 2026-12-23, registro 85d52a3bf7e936610587739b690d16fe53982631 |
| ADR-013 | Dirección confirmó módulo institucional WEB; el stack y mecanismo de integración están en averiguación. Evaluar frontend web (HTML/CSS/JS o tecnología institucional, por confirmar). No fusionar la maqueta Tkinter mientras se decide; preservar rama, auditoría y cuatro capas. No migrar, retirar código previo ni elegir framework anticipadamente. | Contexto confirmado, decisión tecnológica pendiente de Dirección, 2026-12-23 |

Fuente de metodología: repositorio elVladdi/duda_razonble, rama experimental/vlm-direct a f37a2b84b3c90153b5f886f2bc2b3a92e9a22208 (AGENTS, PROTOCOL, CODING_STANDARDS), y main a d474d00557e12e5b1b7356d63925b832941afc2e (gobernanza). No copiar decisiones de motor, métricas ni cronograma al frontend. Cada futura ADR registra contexto, opciones, razón, efecto, fecha y aprobador real.

## Confirmación de contexto ADR-013 — 2026-12-23
Dirección indicó: «No usa angular, solo JSP, HTML, JavaScript». La tecnología del módulo queda informada como JSP/HTML/JavaScript sin Angular. Coordinación propone frontend web sin framework, servido/incluido posteriormente desde JSP; JSP/servidor institucional fuera de la maqueta local. Ver docs/transicion-web.md. No se presumen versiones, compatibilidad de navegador, contrato, autenticación, ni aprobación de migración; mantener PR #3 abierta y no fusionar mientras Dirección decide.
