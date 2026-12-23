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

## CHAT-001 — Cierre integrado
Aprobación expresa Dirección 2026-12-23, agents/tasks/CHAT-001/approval.md, commit 59701f0dda242ba303bb9d75a847aa2a8ddcc777. PR #2 fusionada en c60d7147e762415aff8c6ad936bfd2dd2603eef3; árbol Git idéntico al candidato auditado 789983dde8c3f6fc11281f145df6a13d9fb8d149; no gobernanza en main. RNF-01/05 parciales habilitantes aprobados exclusivamente en ese alcance, 0 RF funcionales; OBSCHAT001-01/02 no bloqueantes en backlog. Comprobación del equipo objetivo, GUI/F5 y desconexión no acreditadas y se mantienen pendientes para validación de CHAT-002 según aplique. No repetir CI idéntica para certificar merge con árbol idéntico.

## CHAT-002 — Evidencia en revisión
Candidato ec8a57810174da4150bad9babb481b441c5cdf75, PR #3 abierta, main base c60d7147e762415aff8c6ad936bfd2dd2603eef3; entrega de gobierno af7ad805ed1ec7b9fd5723077af5ff12095ced7f. Alcance visual RF-01–04/08/09/11 parcial y RNF-01/05 parcial, sin certificación RF funcionales de conversación/envío/adjuntos/descarga/Markdown ni integración. Dos rutas modificadas main.py/workflow, diez añadidas (ocho módulos presentation, test_maqueta.py, perfil F5). CI 51407328559/job 158842080689: 9/9, 3 regresiones y 6 pruebas con sustituto Tkinter; arranque diagnóstico 0, Tk 8.6 importable en Windows CPython 3.11.9. Cero ejecución gráfica observada, calidad visual/F5/equipo objetivo pendientes. Revisión de Coordinación y audit-prompt.md registrados; no declarar cobertura aprobada antes del dictamen y validación Dirección.

## CHAT-002 — Dictamen técnico y suspensión por contexto de integración
677332a37d47a1f1f162f0e7fa45d28f8fd83f85: CONFORME CON OBSERVACIONES NO BLOQUEANTES, versión Tkinter del candidato ec8a57810174da4150bad9babb481b441c5cdf75, PR #3. Auditor real ChatGPT por encargo directo de Dirección, sesión separada (no Copilot). CI 9/9 reutilizada, 3/3 regresiones, VMG 11/11 inspección manual, cero bloqueantes; OBSCHAT002-01/02 no bloqueantes. Validación visual no observada. Dirección confirmó módulo SUNAT web; stack aún en averiguación. Se preserva conformidad únicamente para el alcance de escritorio auditado, no aceptación visual ni cumplimiento del cliente web. No integrar PR #3 ni trasladar automáticamente el dictamen al nuevo stack. Pendiente decisión arquitectónica, no nuevas pruebas ni correcciones.
