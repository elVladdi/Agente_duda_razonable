# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : botones.py
# COMPONENTE     : Presentación / componentes
# OBJETIVO       : Crear botones con aspecto uniforme.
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
# ENTRADAS       : Contenedor, texto y acción opcional
# SALIDAS        : Botón de Tkinter
# DEPENDENCIAS   : tkinter; presentation.styles
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Botones de la interfaz.

Un botón sin acción nace deshabilitado: así ningún control pendiente puede
aparentar que funciona. Las tareas posteriores lo activan al darle una acción.
"""

import tkinter as tk
from collections.abc import Callable

from presentation import styles


def crear_boton(
    padre: tk.Misc,
    texto: str,
    accion: Callable[[], object] | None = None,
    principal: bool = False,
) -> tk.Button:
    """Crea un botón plano; quien lo invoca decide dónde colocarlo.

    Parámetros:
        padre: contenedor del botón.
        texto: etiqueta visible.
        accion: función al pulsar; si es None, el botón queda deshabilitado.
        principal: aplica el color de la acción principal.
    """
    if accion is None:
        fondo = styles.AZUL_SUAVE if principal else styles.GRIS_CONTROL
    else:
        fondo = styles.AZUL if principal else styles.AZUL_SUAVE
    boton = tk.Button(
        padre,
        text=texto,
        font=styles.FUENTE_NEGRITA if principal else styles.FUENTE,
        bg=fondo,
        fg=styles.BLANCO if principal else styles.AZUL,
        activebackground=styles.AZUL_ACTIVO,
        activeforeground=styles.BLANCO,
        disabledforeground=(
            styles.AZUL_APAGADO if principal else styles.TEXTO_SECUNDARIO
        ),
        relief="flat",
        borderwidth=0,
        padx=14,
        pady=7,
        state="disabled" if accion is None else "normal",
    )
    if accion is not None:
        boton.configure(command=accion, cursor="hand2")
    return boton
