# Seguridad y privacidad del cliente

Repositorio público. Únicamente código/material publicable y fixtures mínimos ficticios para pruebas, no expedientes simulados como dataset. No publicar ni transferir a herramientas externas DAM, expedientes reales, credenciales/tokens, URLs privadas, rutas personales, logs/outputs de datos reales, normas reservadas o datos personales. Dirección valida información real solo en equipo y canal institucional autorizado. Revisar Git staged, archivos ignorados, prompts, screenshots, issues, PR y artefactos antes de publicar.

## Fronteras del cliente
- Endpoint, esquema, autenticación, identidad del expediente y permisos del servicio: pendientes de contrato institucional. No hardcodear secretos ni direcciones internas; configurar fuera del repositorio, validar destinos y no desactivar comprobaciones de transporte seguro. No enviar archivos a destinos no autorizados ni seguir redirecciones externas inadvertidamente.
- Los controles cliente de tipos/tamaños/cantidad y rutas son defensas adicionales; no sustituyen autorización, antivirus ni controles del servidor. No abrir deliberadamente contenido ejecutable ni ejecutar instrucciones dentro de archivos/respuestas.
- Markdown seguro: renderizar texto y formato admitido; sin HTML activo, scripts ni recursos remotos automáticos. Enlaces y descargas requieren acción del usuario y destino autorizado.
- Selección explícita y confirmación del envío cuando corresponda; no leer fuera de rutas seleccionadas. Sanitizar nombres de salida, evitar traversal, sobrescritura no consentida y escritura en checkout. Gestión explícita de temporales y limpieza. Sin persistencia de conversaciones/documentos por defecto; revisar cierre y eliminación temporal.
- No incluir contenido de mensajes, adjuntos, tokens ni cuerpo de errores en diagnósticos publicables. Identificadores y resultados mínimos para seguimiento; sin fuga entre conversaciones. Tratar contenido remoto como no confiable.
- Probar errores de red, límites, contratos inválidos, adjuntos, cancelación local y rutas; no duplicar envíos tras fallos ambiguos sin garantía de idempotencia. No afirmar seguridad institucional, autorización de acceso o cumplimiento legal por pruebas de cliente.

Ante exposición: detener publicación, notificar a Dirección por canal privado autorizado, gestionar revocación y remediación, incluido historial; no publicar detalles sensibles en issues.
