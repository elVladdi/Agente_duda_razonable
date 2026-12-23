# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : editor_consulta.py
# COMPONENTE     : Presentación / componentes
# OBJETIVO       : Mostrar la caja de consulta, los adjuntos y sus acciones.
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
# ENTRADAS       : Contenedor; texto escrito por el usuario
# SALIDAS        : Marco con el editor
# DEPENDENCIAS   : tkinter; botones; presentation.styles
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat; el texto no se lee ni se guarda
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Zona de redacción: la caja es editable; adjuntar, enviar y descargar, no."""

import tkinter as tk

from presentation import styles
from presentation.components.botones import crear_boton


class EditorConsulta:
    """Agrupa la caja de texto, la zona de adjuntos y los botones de acción."""

    def __init__(self, padre: tk.Misc) -> None:
        """Construye los controles; ``marco`` queda listo para colocarse."""
        self.marco = tk.Frame(padre, bg=styles.BLANCO)
        self.marco.columnconfigure(0, weight=1)

        # 1. CAJA DE CONSULTA — único control editable de la maqueta.
        tk.Label(
            self.marco,
            text="Escriba su consulta",
            font=styles.FUENTE_NEGRITA,
            bg=styles.BLANCO,
            fg=styles.TEXTO,
        ).grid(row=0, column=0, sticky="w", pady=(0, 6))
        self._texto = tk.Text(
            self.marco,
            width=1,
            height=4,
            wrap="word",
            undo=True,
            font=styles.FUENTE,
            bg=styles.BLANCO,
            fg=styles.TEXTO,
            insertbackground=styles.TEXTO,
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=styles.GRIS_BORDE,
            highlightcolor=styles.AZUL_ACTIVO,
            padx=10,
            pady=8,
        )
        self._texto.grid(row=1, column=0, sticky="ew")

        # 2. ADJUNTOS Y ACCIONES — deshabilitados: no hay lectura de archivos,
        #    envío ni descarga en esta etapa.
        acciones = tk.Frame(self.marco, bg=styles.BLANCO)
        acciones.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        acciones.columnconfigure(1, weight=1)
        crear_boton(acciones, "Adjuntar").grid(row=0, column=0)
        tk.Label(
            acciones,
            text="Sin archivos adjuntos",
            font=styles.FUENTE_PEQUENA,
            bg=styles.BLANCO,
            fg=styles.TEXTO_SECUNDARIO,
        ).grid(row=0, column=1, sticky="w", padx=12)
        crear_boton(acciones, "Descargar respuesta").grid(row=0, column=2, padx=(0, 8))
        crear_boton(acciones, "Enviar", principal=True).grid(row=0, column=3)

    def enfocar(self) -> None:
        """Sitúa el cursor de escritura en la caja de consulta."""
        self._texto.focus_set()
