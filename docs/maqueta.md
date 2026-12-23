# Maqueta gráfica del chat (CHAT-002)

Fecha: 2026-12-23. Versión 0.1.0 (main.py 0.2.0). Código: rama dev/CHAT-002-maqueta, SHA ec8a57810174da4150bad9babb481b441c5cdf75. Pendiente de auditoría y aprobación visual.

## Comandos (desde la raíz del repositorio)
| Comando | Efecto |
|---|---|
| `python main.py` | Diagnóstico sin ventana, igual que en CHAT-001 |
| `python main.py --gui` | Abre el lanzador |
| `python -m unittest discover -s tests -v` | Pruebas; no requieren pantalla ni Tkinter |

Códigos de salida: 0 correcto; 1 si falta Tkinter o no se puede abrir pantalla (se muestra la causa); 2 si el argumento no se reconoce.
Referencia: Python 3.11 con Tkinter. Sin paquetes externos.

## VS Code / F5
`.vscode/launch.json` contiene un único perfil, «CHAT-002 — Maqueta»: ejecuta main.py con `--gui` desde la raíz, en la terminal integrada y con el intérprete seleccionado en VS Code. Requiere la extensión Python con debugpy. No probado. No forma parte del entregable final.

## Flujo real
1. main.py comprueba Tkinter, crea la única raíz Tk e importa presentation solo con `--gui`.
2. launcher.py muestra el ícono y el botón «Abrir chat»; ambos ejecutan la misma acción.
3. chat_window.py crea la ventana y coloca los componentes. Si ya existe, la restaura y la enfoca.
4. Al cerrar el chat, la ventana se destruye, el texto escrito se descarta y el foco vuelve al lanzador.
5. Al cerrar el lanzador se destruye la raíz y termina el proceso.

## Archivos de presentation
| Archivo | Responsabilidad |
|---|---|
| launcher.py | Lanzador y control de ventana única |
| chat_window.py | Ventana, distribución, encabezado y barra de estado |
| styles.py | Paleta y fuentes: aquí se ajusta el diseño |
| components/icono.py | Ícono dibujado con Tkinter e imagen de la barra de título |
| components/botones.py | Botón uniforme; sin acción queda deshabilitado |
| components/panel_prompts.py | Nueva conversación y consultas sugeridas |
| components/panel_conversacion.py | Zona de mensajes desplazable con estado vacío |
| components/editor_consulta.py | Caja editable, adjuntos, descargar y enviar |

presentation solo importa tkinter, biblioteca estándar y sus propios módulos. Las demás capas siguen sin código. No hay `__init__.py`: Python resuelve los paquetes sin ellos.

## Diseño previsto (según código, sin observar en pantalla)
- Ventana de 1000×680, mínimo 820×560, centrada; se reduce si la pantalla es menor.
- Al redimensionar crece la conversación; el panel lateral conserva su ancho.
- Funciona solo la caja de consulta. Los ocho botones del chat están deshabilitados.

## Validación visual pendiente (Dirección, Windows)
1. `python --version`, `python main.py` y `python -m tkinter`.
2. `python main.py --gui` y, aparte, F5.
3. Clic en el ícono: se abre el chat con el cursor en la caja. Segundo clic: no se duplica.
4. Minimizar el chat y pulsar el ícono: se restaura.
5. Redimensionar hasta el mínimo y maximizar: ningún control queda cortado.
6. Revisar legibilidad, colores y el aviso «Modo maqueta — sin conexión API».
7. Cerrar el chat, reabrirlo y cerrar el lanzador: el proceso termina.

## Límites
- Botones de esquinas rectas: Tkinter nativo no ofrece esquinas redondeadas.
- Con escalado de Windows superior al 100 % el texto puede verse algo borroso; no se configuró el reconocimiento de DPI.
- Dentro de la caja de consulta, Tab inserta una tabulación; Ctrl+Tab cambia de control.
