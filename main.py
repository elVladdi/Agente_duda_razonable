# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : main.py
# COMPONENTE     : Punto de entrada (composición)
# OBJETIVO       : Ofrecer un arranque mínimo por CLI que diagnostique el
#                  intérprete y la disponibilidad de importación de Tkinter.
#
# AUTOR          : Vladmir Molleapasa
# DESARROLLO     : CLAUDE CODE
#
# FECHA CREACIÓN : 2026-12-23
# ÚLTIMA REVISIÓN: 2026-12-23
# VERSIÓN        : 0.1.0
#
# TAREA          : CHAT-001
# REQUERIMIENTOS : RNF-01 y RNF-05 (parciales)
# EXPERIMENTO    : No aplica
#
# ENTRADAS       : Ninguna (no lee argumentos, archivos ni variables propias)
# SALIDAS        : Diagnóstico en stdout; código 0 (Tkinter importable) o 1
# DEPENDENCIAS   : Biblioteca estándar de Python; Tkinter se comprueba, no se exige
# RESTRICCIONES  : No abre ventanas, no usa red y no contiene lógica de chat
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Punto de entrada del cliente de chat.

Se ejecuta con ``python main.py`` o F5. Por ahora solo diagnostica el entorno;
las tareas posteriores ensamblarán aquí las capas, sin trasladarles esta
responsabilidad. Importar el módulo no produce efectos.
"""

import importlib
import platform
import sys

# Referencia propuesta por el proyecto, no un mínimo aprobado: solo se informa.
VERSION_REFERENCIA = (3, 11)


def describir_interprete() -> str:
    """Devuelve versión, plataforma y relación con la versión de referencia."""
    referencia = ".".join(map(str, VERSION_REFERENCIA))
    relacion = (
        "coincide con" if sys.version_info[:2] == VERSION_REFERENCIA else "difiere de"
    )
    return (
        f"Python {platform.python_version()} en {platform.system()} "
        f"{platform.machine()} ({relacion} la referencia {referencia})"
    )


def comprobar_tkinter() -> tuple[bool, str]:
    """Comprueba si Tkinter puede importarse, sin crear ninguna ventana.

    Retorna:
        Par (disponible, detalle). Un resultado positivo acredita solo la
        importación; no garantiza pantalla ni apertura real de una ventana.
    """
    # La importación es diferida para poder informar su ausencia sin que falle
    # el arranque. ImportError cubre también la falta de la extensión _tkinter.
    try:
        tkinter = importlib.import_module("tkinter")
    except ImportError as error:
        return False, f"no disponible ({error})"
    return True, f"importable (Tk {tkinter.TkVersion}); apertura de ventana no comprobada"


def main() -> int:
    """Imprime el diagnóstico y devuelve el código de salida del proceso.

    Retorna:
        0 si Tkinter es importable; 1 en caso contrario.
    """
    disponible, detalle = comprobar_tkinter()
    print("Agente de chat de Duda Razonable - diagnóstico de arranque")
    print(f"Intérprete: {describir_interprete()}")
    print(f"Tkinter: {detalle}")
    if not disponible:
        print("Resultado: entorno incompleto; se requiere un Python con Tkinter.")
        return 1
    print("Resultado: fundamentos disponibles.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
