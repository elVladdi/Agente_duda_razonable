# Backlog técnico del frontend

IDs estables; estado vigente en STATUS.md. GOV-001 aprobado y cerrado documentalmente, CHAT-001 aprobado, integrado y cerrado (2026-12-23); CHAT-002/Tkinter conforme técnicamente con observaciones no bloqueantes, PR #3 sin fusión y continuación suspendida mientras se confirma stack del módulo SUNAT web; CHAT-003 y posteriores pendientes, no autorizados por anticipado. El backlog original se conserva como antecedente hasta decisión de arquitectura; no ejecutar nuevas tareas. RF/RNF identificados en docs/requisitos.md; no son numeración del RIN institucional.

| ID | Alcance y entregable | Dependencia | RF/RNF |
|---|---|---|---|
| GOV-001 | Gobierno, roles, arquitectura, requisitos, backlog y primer encargo | Inicialización | Habilitante |
| CHAT-001 | Punto de entrada mínimo, ambiente Python, prueba de arranque y guía | GOV-001 aprobado en rama de gobierno | RNF-01, RNF-05 parcial |
| CHAT-002 | Lanzador con ícono y maqueta gráfica completa: ventana, historial visual, prompts, caja, adjuntar, enviar, descargar, estado; sin API | CHAT-001 | RF-01–04,08,09,11 parcial |
| CHAT-003 | Entidades, reglas propias del chat, puertos y casos de uso mínimos | CHAT-002 | RF-02–06,08–11 parcial; RNF-01 |
| CHAT-004 | Prototipo interactivo Tkinter; conversación, prompts editables antes del envío, adaptador simulado explícito y estados | CHAT-003 | RF-02–04,10,11; RNF-02 parcial |
| CHAT-005 | Cliente REST y ejecución no bloqueante; contrato, autenticación, estados, errores; sin API real no certificar conexión | CHAT-004 + contrato aprobado | RF-05,10,11; RNF-02–05 parcial |
| CHAT-006 | Selección/remoción, validación básica y transferencia de archivos según contrato | CHAT-005 | RF-06,07; RNF-03 |
| CHAT-007 | Texto/Markdown seguro (alcance acordado), bloques/listas/tablas y copia | CHAT-005 | RF-08; RNF-03 |
| CHAT-008 | Mostrar adjuntos recibidos y descarga segura mediante puerto/almacenamiento | CHAT-005 | RF-09; RNF-03 |
| CHAT-009 | Consolidar manejo de errores, cancelación local, estados, límites, aislamiento y pruebas negativas | CHAT-006–008 | RF-10,11; RNF-02–05 |
| CHAT-010 | Adaptación del lanzamiento y configuración al módulo SUNAT; empaquetado si procede | CHAT-009 + mecanismo autorizado | RF-01; RNF-04,05 |
| CHAT-011 | Validación integral, documentación, pruebas de aceptación y transferencia | CHAT-010 | Todos según evidencia |

CHAT-002 debe permitir revisión visual de la maqueta por Dirección; controles no implementados estarán claramente deshabilitados o señalados. CHAT-004 no es conexión real: no utilizar datos reservados ni modelos. La selección de tecnologías y despliegue no se presumen.

## Observaciones no bloqueantes registradas
| ID | Riesgo | Tratamiento propuesto (no autorizado automáticamente) |
|---|---|---|
| OBSCHAT001-01 | Bajo: versiones mayores de acciones CI y etiquetas móviles del entorno pueden cambiar | Evaluar fijación SHA y política de actualización en endurecimiento CI, preferentemente CHAT-009 o encargo habilitante aprobado |
| OBSCHAT001-02 | Bajo: visualización de tildes en consola Windows CI | Revisar codificación cuando sea necesaria para UX/operación, con alcance aprobado; no corrección de CHAT-001 |
| OBSCHAT002-01 | Riesgo de recorte/legibilidad en Tkinter y escalado DPI, no observado | Validación visual solo si se retoma prototipo desktop; para web definir evaluación de redimensionamiento/zoom en encargo propio, no certificar por este dictamen |
| OBSCHAT002-02 | Baja: documentación VMG por etapas no completa en algunas funciones extensas | Aplicar precisión VMG cuando se intervenga el código; conservar criterio para el futuro stack; sin corrección inmediata de la rama Tkinter |
