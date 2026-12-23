# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : chat_window.py
# COMPONENTE     : Presentación / ventana de chat
# OBJETIVO       : Componer la ventana completa de la maqueta.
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
# ENTRADAS       : Raíz de Tkinter y aviso de cierre
# SALIDAS        : Ventana Toplevel
# DEPENDENCIAS   : tkinter; presentation.components; presentation.styles
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Ventana del asistente: la crea el lanzador y ella coloca los componentes."""

import tkinter as tk
from collections.abc import Callable

from presentation import styles
from presentation.components.editor_consulta import EditorConsulta
from presentation.components.panel_conversacion import crear_panel_conversacion
from presentation.components.panel_prompts import crear_panel_prompts

TITULO = "Asistente de Duda Razonable"
MODO_MAQUETA = "Modo maqueta — sin conexión API"
ANCHO, ALTO = 1000, 680
ANCHO_MINIMO, ALTO_MINIMO = 820, 560
# Alto reservado para la barra de título y la barra de tareas del sistema.
MARGEN_VERTICAL = 88


class VentanaChat:
    """Ventana de chat. Su cierre descarta el texto escrito: no hay persistencia."""

    def __init__(self, raiz: tk.Tk, al_cerrar: Callable[[], None]) -> None:
        """Construye y muestra la ventana.

        Parámetros:
            raiz: única raíz Tk de la aplicación.
            al_cerrar: aviso al lanzador, posterior a la destrucción.
        """
        self._al_cerrar = al_cerrar

        # 1. VENTANA — centrada y dentro de la pantalla para no ocultar controles.
        self._ventana = tk.Toplevel(raiz, bg=styles.BLANCO)
        self._ventana.title(TITULO)
        ancho_pantalla = raiz.winfo_screenwidth()
        alto_util = raiz.winfo_screenheight() - MARGEN_VERTICAL
        ancho, alto = min(ANCHO, ancho_pantalla), min(ALTO, alto_util)
        x, y = (ancho_pantalla - ancho) // 2, (alto_util - alto) // 2
        self._ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
        self._ventana.minsize(min(ANCHO_MINIMO, ancho), min(ALTO_MINIMO, alto))
        self._ventana.protocol("WM_DELETE_WINDOW", self.cerrar)

        # 2. DISTRIBUCIÓN — al redimensionar crece solo la conversación.
        self._ventana.rowconfigure(1, weight=1)
        self._ventana.columnconfigure(1, weight=1)
        self._crear_encabezado().grid(row=0, column=0, columnspan=2, sticky="ew")
        crear_panel_prompts(self._ventana).grid(
            row=1, column=0, rowspan=2, sticky="ns"
        )
        crear_panel_conversacion(self._ventana).grid(
            row=1, column=1, sticky="nsew", padx=20, pady=(16, 12)
        )
        self._editor = EditorConsulta(self._ventana)
        self._editor.marco.grid(row=2, column=1, sticky="ew", padx=20, pady=(0, 16))
        self._crear_barra_estado().grid(row=3, column=0, columnspan=2, sticky="ew")

        # 3. FOCO INICIAL — el usuario puede escribir sin pulsar antes la caja.
        self._editor.enfocar()

    def _crear_encabezado(self) -> tk.Frame:
        """Crea la franja superior con el título y el aviso de maqueta."""
        franja = tk.Frame(self._ventana, bg=styles.AZUL, padx=20, pady=14)
        tk.Label(
            franja,
            text=TITULO,
            font=styles.FUENTE_TITULO,
            bg=styles.AZUL,
            fg=styles.BLANCO,
        ).pack(side="left")
        tk.Label(
            franja,
            text=MODO_MAQUETA,
            font=styles.FUENTE_NEGRITA,
            bg=styles.AZUL_SUAVE,
            fg=styles.AZUL,
            padx=12,
            pady=4,
        ).pack(side="right")
        return franja

    def _crear_barra_estado(self) -> tk.Label:
        """Crea la línea donde se informará el procesamiento y la respuesta."""
        return tk.Label(
            self._ventana,
            text="Estado: sin actividad. El envío y las respuestas aún no están disponibles.",
            font=styles.FUENTE_PEQUENA,
            bg=styles.GRIS_CONTROL,
            fg=styles.TEXTO_SECUNDARIO,
            anchor="w",
            padx=20,
            pady=5,
        )

    def mostrar(self) -> None:
        """Restaura la ventana si está minimizada, la trae al frente y la enfoca."""
        self._ventana.deiconify()
        self._ventana.lift()
        self._editor.enfocar()

    def cerrar(self) -> None:
        """Destruye la ventana y avisa al lanzador."""
        self._ventana.destroy()
        self._al_cerrar()
