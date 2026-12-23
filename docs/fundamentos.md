# Fundamentos ejecutables (CHAT-001)

Fecha: 2026-12-23. Versión 0.1.0. Código: rama dev/CHAT-001-fundamentos, SHA 789983dde8c3f6fc11281f145df6a13d9fb8d149. Pendiente de auditoría y aprobación.

## Comandos (desde la raíz del repositorio)
- Arranque: `python main.py`
- Pruebas: `python -m unittest discover -s tests -p test_fundamentos.py -v`

No requieren instalar paquetes ni disponer de pantalla.

## VS Code / F5
Abrir la carpeta del repositorio, seleccionar un intérprete con «Python: Select Interpreter», abrir main.py y pulsar F5 eligiendo «Python File». Requiere la extensión Python de VS Code. El repositorio no incluye perfil de depuración. Procedimiento documentado, no probado.

## Contrato de main.py
| Código | Significado |
|---|---|
| 0 | Tkinter es importable |
| 1 | Tkinter no es importable; se muestra la causa |

La versión de Python se informa frente a la referencia propuesta (3.11), pero no altera el código de salida: esa referencia aún no es un mínimo aprobado.

## Flujo y capas
main.py → describir_interprete y comprobar_tkinter → diagnóstico en stdout → código de salida.

main.py es el punto de composición. Las cuatro capas siguen sin código, por lo que todavía no hay dependencias entre ellas que verificar. No se crearon `__init__.py`: no hay módulos que importar.

## Límites
- Tkinter importable no equivale a ventana abierta; esa apertura no se ha probado.
- Sin comprobación en el equipo objetivo, en laboratorio ni sin conexión.
- Si Tkinter falta en Windows, el instalador oficial de Python lo ofrece como componente «tcl/tk and IDLE». Su instalación requiere autorización.
