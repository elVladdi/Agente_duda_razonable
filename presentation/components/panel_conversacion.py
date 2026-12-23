# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : panel_conversacion.py
# COMPONENTE     : Presentación / componentes
# OBJETIVO       : Mostrar la zona desplazable de la conversación.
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
# SALIDAS        : Marco con el estado vacío
# DEPENDENCIAS   : tkinter; presentation.styles
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat; no interpreta Markdown
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Panel central de mensajes, por ahora solo con su estado vacío.

Usa un Text de solo lectura porque admite estilos por tramo, lo que permitirá
presentar texto con formato en CHAT-007 sin cambiar de control.
"""

import tkinter as tk

from presentation import styles


def crear_panel_conversacion(padre: tk.Misc) -> tk.Frame:
    """Crea el panel de mensajes con barra de desplazamiento."""
    panel = tk.Frame(
        padre,
        bg=styles.BLANCO,
        highlightthickness=1,
        highlightbackground=styles.GRIS_BORDE,
    )
    panel.rowconfigure(0, weight=1)
    panel.columnconfigure(0, weight=1)

    # Tamaño mínimo de 1x1: el espacio lo asigna la ventana, no el contenido.
    texto = tk.Text(
        panel,
        width=1,
        height=1,
        wrap="word",
        font=styles.FUENTE,
        bg=styles.BLANCO,
        fg=styles.TEXTO_SECUNDARIO,
        relief="flat",
        borderwidth=0,
        highlightthickness=0,
        padx=24,
        pady=16,
        cursor="arrow",
        takefocus=False,
    )
    barra = tk.Scrollbar(panel, orient="vertical", command=texto.yview)
    texto.configure(yscrollcommand=barra.set)
    texto.grid(row=0, column=0, sticky="nsew")
    barra.grid(row=0, column=1, sticky="ns")

    texto.tag_configure(
        "titulo",
        font=styles.FUENTE_SUBTITULO,
        foreground=styles.AZUL,
        justify="center",
        spacing1=48,
        spacing3=8,
    )
    texto.tag_configure("detalle", justify="center", spacing3=4)
    texto.insert("end", "Aún no hay mensajes\n", "titulo")
    texto.insert(
        "end",
        "Aquí se mostrarán sus consultas y las respuestas del asistente.\n"
        "Esta versión es una maqueta: no envía consultas ni analiza documentos.",
        "detalle",
    )
    texto.configure(state="disabled")
    return panel
