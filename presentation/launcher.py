# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : launcher.py
# COMPONENTE     : Presentación / lanzador
# OBJETIVO       : Mostrar el ícono que abre el chat y controlar su ventana única.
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
# ENTRADAS       : Raíz de Tkinter creada por main.py
# SALIDAS        : Ventana del lanzador y bucle de eventos
# DEPENDENCIAS   : tkinter; presentation.chat_window; presentation.components
# RESTRICCIONES  : Solo presentación; sin red, archivos ni lógica de chat; sin bandeja del sistema
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Lanzador de escritorio.

Flujo: main.py crea la raíz y llama a ``ejecutar``; el lanzador abre como máximo
una ventana de chat. Cerrar el lanzador destruye la raíz, y con ella el chat,
lo que termina el bucle de eventos.
"""

import tkinter as tk

from presentation import styles
from presentation.chat_window import VentanaChat
from presentation.components.botones import crear_boton
from presentation.components.icono import crear_icono_lanzador, crear_imagen_ventana


class Lanzador:
    """Ventana pequeña con el ícono del chat."""

    def __init__(self, raiz: tk.Tk) -> None:
        """Construye los controles sobre la raíz recibida."""
        self._raiz = raiz
        self._chat: VentanaChat | None = None
        raiz.title("Duda Razonable")
        raiz.configure(bg=styles.BLANCO, padx=36, pady=24)
        raiz.resizable(False, False)
        # Se conserva la referencia para que Tkinter no borre la imagen.
        self._imagen = crear_imagen_ventana(raiz)
        raiz.iconphoto(True, self._imagen)

        crear_icono_lanzador(raiz, self.abrir_chat).pack()
        tk.Label(
            raiz,
            text="Asistente de Duda Razonable",
            font=styles.FUENTE_NEGRITA,
            bg=styles.BLANCO,
            fg=styles.TEXTO,
        ).pack(pady=(12, 14))
        # El botón repite la acción del ícono y la hace accesible por teclado.
        boton = crear_boton(raiz, "Abrir chat", self.abrir_chat, principal=True)
        boton.bind("<Return>", lambda _evento: self.abrir_chat())
        boton.pack(fill="x")
        boton.focus_set()

    def abrir_chat(self) -> None:
        """Abre el chat o, si ya está abierto, lo muestra sin duplicarlo."""
        if self._chat is None:
            self._chat = VentanaChat(self._raiz, self._al_cerrar_chat)
        else:
            self._chat.mostrar()

    def _al_cerrar_chat(self) -> None:
        """Olvida la ventana cerrada y devuelve el foco al lanzador."""
        self._chat = None
        self._raiz.deiconify()
        self._raiz.lift()
        self._raiz.focus_force()


def ejecutar(raiz: tk.Tk) -> None:
    """Muestra el lanzador y bloquea hasta que el usuario lo cierre."""
    Lanzador(raiz)
    raiz.mainloop()
