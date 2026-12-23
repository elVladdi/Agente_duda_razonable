# Trazabilidad de requisitos

Fuente: docs/requisitos.md. Cobertura inicial cero; la asociación indica planificación, no implementación ni aceptación.

| RF/RNF | Tarea | Evidencia prevista |
|---|---|---|
| RF-01 | CHAT-002,010 | Apertura desde ícono, cierre e integración autorizada |
| RF-02,03,04 | CHAT-002–004 | Maqueta aprobada, conversación y editor, prompts |
| RF-05 | CHAT-005 | Contrato y pruebas cliente REST, prueba autorizada si disponible |
| RF-06,07 | CHAT-006 | Selección/remoción, límites, transferencia |
| RF-08 | CHAT-007 | Texto y Markdown seguro |
| RF-09 | CHAT-008 | Lista de resultados, descarga y rutas seguras |
| RF-10,11 | CHAT-004,005,009 | Estados, errores, control de espera, sesiones |
| RNF-01,05 | CHAT-001–011 | Dependencias, pruebas, documentación, portabilidad |
| RNF-02,03,04 | CHAT-004–010 | UI responsiva, seguridad, configuración y contrato |

Al cerrar cada tarea: ID, requisitos cubiertos parcial/total y exclusiones, rutas, comandos/pruebas y resultados, SHA técnico, CI/PR, dictamen del auditor designado, validación y aprobación humana. No atribuir RF a un esqueleto ni confundir simulación con integración real. Cada registro queda versionado.

## CHAT-001 — Evidencia y conformidad técnica
Candidato 789983dde8c3f6fc11281f145df6a13d9fb8d149, PR #2, main base 6cfd6eb18cca8659520f113baa5d2f1c315de9c3. RNF-01/05: evidencia parcial habilitante (punto de entrada CLI, estructura preservada, documentación y pruebas) sin RF funcionales, sin implementación de capas ni certificación de portabilidad. CI 51393709280/job 158794686890: 3/3, arranque 0, Python Windows 3.11.9 con Tk 8.6 importable. Entrega 7295c124da6eb282b71e10a19ddae8d2d9ed4f72; auditoría 85d52a3bf7e936610587739b690d16fe53982631: CONFORME CON OBSERVACIONES NO BLOQUEANTES, 3/3 CI reutilizada, 4/4 VMG inspección manual, cero bloqueantes, OBSCHAT001-01 y OBSCHAT001-02 bajas. Auditor real ChatGPT por encargo directo de Dirección en sesión separada; no Copilot. Ver response.md, coordinator-review-01.md, audit-response.md y coordinator-review-02.md de CHAT-001. Pendiente comprobación en equipo objetivo, aprobación humana e integración de PR #2. No declarar cobertura RF funcional, operación offline o GUI acreditadas.
