# CHAT-001 — Fundamentos ejecutables del cliente (encargo autorizado)

Rol: Codex. Estado: AUTORIZADO el 2026-12-23 tras aprobación de GOV-001 en la rama permanente gov/GOV-001-inicializacion; ver agents/tasks/GOV-001/approval.md. No fusionar gobierno con main. Verificar SHA de main (base inicial 6cfd6eb18cca8659520f113baa5d2f1c315de9c3) y crear dev/CHAT-001-fundamentos. Leer AGENTS.md, PROTOCOL.md, SECURITY.md, CODING_STANDARDS.md, STATUS.md y docs/arquitectura.md en gov/GOV-001-inicializacion, con el SHA de gobierno indicado por Coordinación. Crear rama técnica desde main; no copiar los documentos de gobierno a dicha rama. RNF-01 y RNF-05 parciales; sin RF funcionales ni experimento documental.

## Objetivo
Obtener un arranque mínimo ejecutable del proyecto y pruebas de fundamentos, sin implementar la maqueta ni comunicación API.

## Alcance y criterios de aceptación
- Preservar los 13 directorios técnicos. Preparar un punto de entrada mínimo (main.py) verificable por CLI, con diagnóstico claro de intérprete y disponibilidad de Tkinter; no abrir una GUI real o exigir pantalla para pruebas de fundamentos. Diferenciar importación de Tkinter de apertura real. Sin lógica de chat ni red.
- Referencia propuesta Python 3.11/Windows x64; comprobar entorno disponible y registrar versiones reales, no cambiar intérpretes o instalar dependencias sin autorización. Preferir biblioteca estándar y unittest. Si Tkinter no está instalado en entorno de prueba, informar bloqueo/limitación sin ocultarlo ni instalarlo por iniciativa propia.
- Definir inicialización de paquetes solo donde sea necesaria y conservar dependencias hacia el interior. Preparar mínima prueba de importación/arranque y resultado/diagnóstico negativo mediante sustitución de dependencia si procede. No crear módulos de negocio vacíos para completar taxonomía.
- Documentar comandos de ejecución, pruebas y forma de uso en VS Code/F5 cuando proceda, plataforma y limitaciones. No afirmar disponibilidad de pantalla, Tkinter real, funcionamiento en laboratorio, ni instalación offline sin evidencia. Preparar CI mínima reproducible para pruebas en PR; no descargar modelos ni usar credenciales/datos reales. Si CI no está disponible informar.
- Cumplir encabezado oficial, docstrings, tipado, bloques VMG pertinentes y comentarios en español. No modificar criterios de gobierno.

## Rutas permitidas
main.py; __init__.py estrictamente necesarios dentro de los 13 directorios existentes (no nuevos subdirectorios técnicos); tests/test_fundamentos.py y __init__.py si necesario; .gitignore; .github/workflows/chat-001.yml si CI disponible; ninguna ruta de gobierno en la rama técnica. En gov/GOV-001-inicializacion, y mediante commit separado, se permiten docs/fundamentos.md y agents/tasks/CHAT-001/response.md. Conservar .gitkeep y README. No introducir otras rutas ni dependencias sin autorización. Configuración F5 solo documentada en esta tarea, no crear perfil salvo aprobación posterior.

## Evidencia y entrega
Ejecutar únicamente smoke y pruebas directamente relacionadas, por ejemplo python main.py y python -m unittest discover -s tests -p test_fundamentos.py -v, adaptando y registrando comandos realmente aplicados. Revisión staged y arquitectura/documentación. Abrir PR a main sin fusionar; registrar fecha, entorno, cambios, archivos, pruebas/comandos, resultado, limitaciones, SHA técnico, PR y estado CI en response.md de la rama de gobierno. No crear aprobación ni informe de auditoría en nombre de Copilot.

## Exclusiones
No implementar ícono ni maqueta (CHAT-002), entidades funcionales (CHAT-003), conversaciones/prompts (CHAT-004), REST, adjuntos, Markdown, descargas, backend, inferencia, ni instalar dependencias. No usar expedientes o datos reales. No iniciar CHAT-002.
