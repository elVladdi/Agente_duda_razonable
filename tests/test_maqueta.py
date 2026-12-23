# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : test_maqueta.py
# COMPONENTE     : Pruebas de la maqueta
# OBJETIVO       : Verificar el modo GUI, sus errores y la ventana única sin pantalla.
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
# ENTRADAS       : main.py y presentation; sustituto de tkinter
# SALIDAS        : Resultado de unittest
# DEPENDENCIAS   : Biblioteca estándar de Python
# RESTRICCIONES  : Ejecutar desde la raíz; no acredita aspecto ni GUI real
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Pruebas de la maqueta con un tkinter sustituto.

Acreditan decisiones y llamadas propias. No acreditan que Tk acepte cada opción
ni cómo se ve la ventana: eso exige una validación visual real.
"""

import contextlib
import importlib
import io
import sys
import unittest
from typing import Any
from unittest import mock

import main


class ErrorTcl(Exception):
    """Sustituye a tkinter.TclError."""


class PruebasMaqueta(unittest.TestCase):
    """Cada prueba parte de un tkinter sustituto y sin presentation cargado."""

    def setUp(self) -> None:
        """Instala el sustituto; al terminar se restauran los módulos."""
        self.tk = mock.MagicMock(TkVersion=8.6, TclError=ErrorTcl)
        self.raiz = self.tk.Tk.return_value
        self.raiz.winfo_screenwidth.return_value = 1366
        self.raiz.winfo_screenheight.return_value = 768
        parche = mock.patch.dict(sys.modules, {"tkinter": self.tk})
        parche.start()
        self.addCleanup(parche.stop)

    def ejecutar(self, *argumentos: str) -> tuple[int, str]:
        """Ejecuta main con argumentos; devuelve código y salida."""
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = main.main(argumentos)
        return codigo, salida.getvalue()

    def crear_lanzador(self) -> Any:
        """Crea el lanzador real sobre la raíz sustituta."""
        return importlib.import_module("presentation.launcher").Lanzador(self.raiz)

    def test_diagnostico_no_carga_la_interfaz(self) -> None:
        """Sin --gui no se crea la raíz ni se importa presentation."""
        codigo, _ = self.ejecutar()
        self.assertEqual(codigo, 0)
        self.tk.Tk.assert_not_called()
        self.assertNotIn("presentation.launcher", sys.modules)

    def test_gui_inicia_el_bucle(self) -> None:
        """Con --gui se crea una sola raíz y se entra en su bucle de eventos."""
        codigo, _ = self.ejecutar("--gui")
        self.assertEqual(codigo, 0)
        self.tk.Tk.assert_called_once_with()
        self.raiz.mainloop.assert_called_once_with()

    def test_gui_sin_tkinter(self) -> None:
        """Negativa: sin Tkinter se informa la causa y se devuelve 1."""
        with mock.patch.dict(sys.modules, {"tkinter": None}):
            codigo, salida = self.ejecutar("--gui")
        self.assertEqual(codigo, 1)
        self.assertIn("Tkinter: no disponible", salida)

    def test_gui_sin_pantalla(self) -> None:
        """Negativa: si Tk no abre la pantalla se informa y no se carga la UI."""
        self.tk.Tk.side_effect = ErrorTcl("no display")
        codigo, salida = self.ejecutar("--gui")
        self.assertEqual(codigo, 1)
        self.assertIn("no se pudo abrir la ventana (no display)", salida)
        self.assertNotIn("presentation.launcher", sys.modules)

    def test_ventana_unica_cierre_y_reapertura(self) -> None:
        """Abrir dos veces reutiliza la ventana; tras cerrarla se crea otra."""
        lanzador = self.crear_lanzador()
        self.tk.Toplevel.assert_not_called()
        ventana = self.tk.Toplevel.return_value

        lanzador.abrir_chat()
        lanzador.abrir_chat()
        self.tk.Toplevel.assert_called_once()
        ventana.lift.assert_called_once_with()

        # Se invoca el manejador registrado, como haría el botón de cierre.
        evento, cerrar = ventana.protocol.call_args.args
        self.assertEqual(evento, "WM_DELETE_WINDOW")
        cerrar()
        ventana.destroy.assert_called_once_with()
        self.raiz.focus_force.assert_called_once_with()
        self.raiz.destroy.assert_not_called()

        lanzador.abrir_chat()
        self.assertEqual(self.tk.Toplevel.call_count, 2)

    def test_controles_pendientes_deshabilitados(self) -> None:
        """Todos los botones del chat existen y ninguno aparenta funcionar."""
        lanzador = self.crear_lanzador()
        self.tk.Button.reset_mock()
        lanzador.abrir_chat()
        estados = {
            llamada.kwargs["text"]: llamada.kwargs["state"]
            for llamada in self.tk.Button.call_args_list
        }
        esperados = {
            "Nueva conversación",
            "Identificar documentos",
            "Contrastar factura y DAM",
            "Evaluar documentos comerciales",
            "Elaborar resumen documental",
            "Adjuntar",
            "Descargar respuesta",
            "Enviar",
        }
        self.assertEqual(estados, dict.fromkeys(esperados, "disabled"))
        textos = [ll.kwargs.get("text") for ll in self.tk.Label.call_args_list]
        self.assertIn("Modo maqueta — sin conexión API", textos)


if __name__ == "__main__":
    unittest.main()
