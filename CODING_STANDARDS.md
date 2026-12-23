# Estándares obligatorios — VMG

Adaptación del estándar del proyecto principal: duda_razonble, rama experimental/vlm-direct, commit f37a2b84b3c90153b5f886f2bc2b3a92e9a22208, CODING_STANDARDS.md y templates/header_python.txt. Aplicar desde el primer archivo propio y en cada cambio posterior, incluidos scripts, pruebas y configuraciones comentables.

## Encabezado e historial
Usar templates/header_python.txt. AUTOR: Vladmir Molleapasa. DESARROLLO: CODEX si realmente corresponde; identificar otro agente o intervención VMG si corresponde. Fecha ISO real de creación invariable, revisión actualizada, versión coherente, tarea, RF, experimento (No aplica cuando corresponda), entradas, salidas, dependencias, restricciones e historial acumulativo con autor real. Respetar shebang y sintaxis. No inventar autorías, fechas ni evidencia. Los archivos generados no se editan a mano; documentar generación y versión. Configuración sin comentarios: guía complementaria.

## Documentación de tres niveles
1. Arquitectura: guía versionada con diagrama de capas, dependencias, llamadas y flujo de datos real, punto de entrada CLI/F5, configuración, contratos de puertos y API (campos, tipos, unidades, obligatorios y valores), manejo de errores, almacenamiento, límites, seguridad y extensión. Diferenciar propuesto/implementado/probado. Mantener una fuente de verdad; ejemplos mínimos sin datos reales.
2. Módulo: propósito, posición en flujo, responsabilidades y exclusiones, entradas/salidas, dependencias y efectos. Docstrings en español; referencias a guía y contratos.
3. Función/método/clase: nombres claros, type hints cuando proceda, docstrings en español con finalidad, parámetros, retornos, excepciones, precondiciones y efectos relevantes. En operaciones extensas, la documentación explica también invocadores y ubicación en el flujo.

## Patrón VMG: documentación interna
Las funciones extensas y de orquestación deben dividir el cuerpo en etapas visibles y numeradas en orden de ejecución, con separadores y encabezados descriptivos. Explicar qué, por qué, datos, resultado y límites de cada bloque. Señalar expresamente la instrucción de lectura, validación, construcción de solicitud/prompt, envío HTTP, recepción, render Markdown, descarga, manejo de error y trazabilidad allí donde exista. No repetir sintaxis trivial ni inventar garantías. Ejemplo de bloque: 1. VALIDACIÓN DE ENTRADA — comprobar restricciones antes de efectuar una operación externa. En pruebas, explicar configuración, acción, aserciones, negativas y lo que efectivamente se acredita. Auxiliares triviales: docstring preciso, sin bloques artificiales.

## Ubicación del estándar
La plantilla, guía de arquitectura, guías de desarrollo y registros de comprobación se mantienen en gov/GOV-001-inicializacion, separados del entregable. Los encabezados, docstrings y comentarios VMG propios del código permanecen dentro de los archivos técnicos, sin copiar documentos de gobernanza a main. Referenciar rutas con rama/SHA cuando se necesite consultar una guía.

## Diseño y aceptación
- Dependencia hacia el interior; composición explícita e interfaces mínimas. Preferir soluciones simples, sustituibles y biblioteca estándar; no introducir abstracciones por anticipación.
- UI y transporte separados; actualizaciones de widgets desde el hilo de UI; no bloquear la interacción durante comunicación o procesamiento de archivos.
- La documentación es criterio de aceptación. Codex entrega mapa de archivos, comandos, resultados y control de encabezados/contratos; Copilot comprueba suficiencia semántica y coherencia recorriendo el flujo real. Un verificador automático podrá añadirse con encargo autorizado; no presumir que existe.
- Cambios solo documentales: diff y, cuando corresponda, equivalencia lógica; no repetir pruebas funcionales si no hay impacto. Registrar limitaciones.
