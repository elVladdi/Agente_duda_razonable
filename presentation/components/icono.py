# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : icono.py
# COMPONENTE     : Presentación / componentes
# OBJETIVO       : Dibujar el ícono propio del chat con recursos nativos.
#
# AUTOR          : Vladmir Molleapasa
# DESARROLLO     : CLAUDE CODE
#
# FECHA CREACIÓN : 2026-12-23
# ÚLTIMA REVISIÓN: 2026-12-23
# VERSIÓN        : 0.1.0
#
# TAREA          : CHAT-002
# REQUERIMIENTOS : RNF-01 y RNF-05; presentación parcial de RF-01–04, 08, 09, 11
# EXPERIMENTO    : No aplica
#
# ENTRADAS       : Contenedor o raíz de Tkinter
# SALIDAS        : Lienzo del lanzador e imagen de ventana
# DEPENDENCIAS   : tkinter; presentation.styles
# RESTRICCIONES  : Sin archivos de imagen ni logotipos institucionales
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Ícono del chat: un globo de diálogo blanco sobre azul, sin archivos externos."""

import tkinter as tk
from collections.abc import Callable

from presentation import styles


def crear_icono_lanzador(padre: tk.Misc, accion: Callable[[], object]) -> tk.Canvas:
    """Crea el ícono de 96 px que ejecuta la acción al hacer clic."""
    lienzo = tk.Canvas(
        padre,
        width=96,
        height=96,
        bg=styles.BLANCO,
        highlightthickness=0,
        cursor="hand2",
    )
    lienzo.create_oval(2, 2, 94, 94, fill=styles.AZUL, outline="")
    lienzo.create_oval(22, 26, 74, 64, fill=styles.BLANCO, outline="")
    lienzo.create_polygon(32, 56, 28, 75, 50, 62, fill=styles.BLANCO, outline="")
    for x in (34, 45, 56):
        lienzo.create_oval(x, 42, x + 6, 48, fill=styles.AZUL, outline="")
    lienzo.bind("<Button-1>", lambda _evento: accion())
    return lienzo


def crear_imagen_ventana(raiz: tk.Misc) -> tk.PhotoImage:
    """Crea el ícono de 32 px para la barra de título.

    Quien lo invoca debe conservar la referencia: Tkinter borra la imagen
    cuando el objeto de Python se libera.
    """
    imagen = tk.PhotoImage(master=raiz, width=32, height=32)
    imagen.put(styles.AZUL, to=(0, 0, 32, 32))
    imagen.put(styles.BLANCO, to=(5, 7, 27, 21))
    imagen.put(styles.BLANCO, to=(8, 21, 13, 26))
    for x in (9, 15, 21):
        imagen.put(styles.AZUL, to=(x, 13, x + 3, 16))
    return imagen
