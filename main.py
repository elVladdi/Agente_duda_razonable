# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : main.py
# COMPONENTE     : Punto de entrada (composición)
# OBJETIVO       : Diagnosticar por CLI el intérprete y Tkinter y, con --gui,
#                  abrir la maqueta gráfica del chat.
#
# AUTOR          : Vladmir Molleapasa
# DESARROLLO     : CLAUDE CODE
#
# FECHA CREACIÓN : 2026-12-23
# ÚLTIMA REVISIÓN: 2026-12-23
# VERSIÓN        : 0.2.0
#
# TAREA          : CHAT-001, CHAT-002
# REQUERIMIENTOS : RNF-01, RNF-05 y RF-01 (parciales)
# EXPERIMENTO    : No aplica
#
# ENTRADAS       : Argumento opcional --gui; no lee archivos ni variables propias
# SALIDAS        : Diagnóstico en stdout o ventana; código 0 (correcto), 1
#                  (entorno incompleto) o 2 (argumento no reconocido)
# DEPENDENCIAS   : Biblioteca estándar de Python; Tkinter se comprueba, no se exige
# RESTRICCIONES  : Solo abre ventanas con --gui; sin red ni lógica de chat
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# 2026-12-23  0.2.0     Claude Code  Modo --gui con importación diferida (CHAT-002).
# =============================================================================
"""Punto de entrada del cliente de chat.

``python main.py`` diagnostica el entorno sin abrir ventanas y
``python main.py --gui`` abre la maqueta. Aquí se ensamblan las capas; por ahora
solo existe presentation. Importar el módulo no produce efectos.
"""

import argparse
import importlib
import platform
import sys
from collections.abc import Sequence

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


def diagnosticar() -> int:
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


def abrir_interfaz() -> int:
    """Abre la maqueta y bloquea hasta que el usuario cierre el lanzador.

    Retorna:
        0 tras un cierre normal; 1 si falta Tkinter o no se puede abrir pantalla.
    """
    # 1. DISPONIBILIDAD — si falta Tkinter se informa la causa y se termina.
    disponible, detalle = comprobar_tkinter()
    if not disponible:
        print(f"Tkinter: {detalle}")
        return 1

    # 2. PANTALLA — solo se captura el fallo al crear la raíz; un error posterior
    #    sería un defecto de la interfaz y no debe confundirse con el entorno.
    import tkinter

    try:
        raiz = tkinter.Tk()
    except tkinter.TclError as error:
        print(f"Interfaz: no se pudo abrir la ventana ({error})")
        return 1

    # 3. COMPOSICIÓN — la importación diferida mantiene el diagnóstico sin UI.
    from presentation.launcher import ejecutar

    ejecutar(raiz)
    return 0


def main(argumentos: Sequence[str] = ()) -> int:
    """Selecciona el modo según los argumentos y devuelve el código de salida.

    Excepciones:
        SystemExit: la emite argparse con --help o un argumento no reconocido.
    """
    analizador = argparse.ArgumentParser(
        description="Agente de chat de Duda Razonable. Sin opciones, diagnostica."
    )
    analizador.add_argument(
        "--gui", action="store_true", help="abre la maqueta gráfica"
    )
    opciones = analizador.parse_args(argumentos)
    return abrir_interfaz() if opciones.gui else diagnosticar()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
