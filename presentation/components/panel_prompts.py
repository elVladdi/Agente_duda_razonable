# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : panel_prompts.py
# COMPONENTE     : Presentación / componentes
# OBJETIVO       : Mostrar la nueva conversación y las consultas sugeridas.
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
# ENTRADAS       : Contenedor
# SALIDAS        : Marco con controles pendientes
# DEPENDENCIAS   : tkinter; botones; presentation.styles
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Panel lateral. Los textos funcionales de los prompts se definen en CHAT-004."""

import tkinter as tk

from presentation import styles
from presentation.components.botones import crear_boton

ETIQUETAS_PROMPTS = (
    "Identificar documentos",
    "Contrastar factura y DAM",
    "Evaluar documentos comerciales",
    "Elaborar resumen documental",
)


def crear_panel_prompts(padre: tk.Misc) -> tk.Frame:
    """Crea el panel lateral; todos sus botones están deshabilitados."""
    panel = tk.Frame(padre, bg=styles.GRIS_FONDO, padx=16, pady=16)
    crear_boton(panel, "Nueva conversación", principal=True).pack(fill="x")
    tk.Label(
        panel,
        text="Consultas sugeridas",
        font=styles.FUENTE_NEGRITA,
        bg=styles.GRIS_FONDO,
        fg=styles.TEXTO,
        anchor="w",
    ).pack(fill="x", pady=(20, 8))
    for etiqueta in ETIQUETAS_PROMPTS:
        boton = crear_boton(panel, etiqueta)
        boton.configure(anchor="w")
        boton.pack(fill="x", pady=(0, 8))
    tk.Label(
        panel,
        text="Los botones atenuados están pendientes y se activarán en próximas etapas.",
        font=styles.FUENTE_PEQUENA,
        bg=styles.GRIS_FONDO,
        fg=styles.TEXTO_SECUNDARIO,
        justify="left",
        anchor="w",
        wraplength=210,
    ).pack(fill="x", pady=(8, 0))
    return panel
