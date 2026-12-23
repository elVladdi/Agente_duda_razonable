# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : test_fundamentos.py
# COMPONENTE     : Pruebas de fundamentos
# OBJETIVO       : Verificar el arranque por CLI y el diagnóstico de Tkinter,
#                  positivo y negativo, sin requerir pantalla.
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
# ENTRADAS       : main.py; sustitutos ficticios de Tkinter
# SALIDAS        : Resultado de unittest
# DEPENDENCIAS   : Biblioteca estándar de Python
# RESTRICCIONES  : Ejecutar desde la raíz del repositorio; no acredita GUI real
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Pruebas del punto de entrada, independientes de que Tkinter esté instalado."""

import contextlib
import io
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

import main

RAIZ = Path(__file__).resolve().parents[1]


class PruebasFundamentos(unittest.TestCase):
    """Acredita el contrato de salida de main.py, no la apertura de ventanas."""

    def ejecutar_con(self, **sustitucion: object) -> tuple[int, str]:
        """Ejecuta main() sustituyendo la importación; devuelve código y salida."""
        salida = io.StringIO()
        with mock.patch("main.importlib.import_module", **sustitucion):
            with contextlib.redirect_stdout(salida):
                codigo = main.main()
        return codigo, salida.getvalue()

    def test_tkinter_importable_sin_abrir_ventana(self) -> None:
        """Con un Tkinter ficticio, el código es 0 y nunca se invoca Tk()."""
        tkinter_falso = mock.Mock(TkVersion=8.6)
        codigo, salida = self.ejecutar_con(return_value=tkinter_falso)
        self.assertEqual(codigo, 0)
        self.assertIn("Tkinter: importable (Tk 8.6)", salida)
        tkinter_falso.Tk.assert_not_called()

    def test_tkinter_ausente(self) -> None:
        """Negativa: la ausencia se informa con su causa y código 1."""
        codigo, salida = self.ejecutar_con(side_effect=ImportError("falta _tkinter"))
        self.assertEqual(codigo, 1)
        self.assertIn("Tkinter: no disponible (falta _tkinter)", salida)
        self.assertIn("entorno incompleto", salida)

    def test_arranque_real_por_cli(self) -> None:
        """El proceso real termina con un diagnóstico coherente y sin excepción."""
        proceso = subprocess.run(
            [sys.executable, "-X", "utf8", str(RAIZ / "main.py")],
            capture_output=True,
            encoding="utf-8",
            timeout=30,
        )
        # El código depende del entorno, pero debe concordar con lo informado.
        esperado = 0 if "Tkinter: importable" in proceso.stdout else 1
        self.assertEqual(proceso.returncode, esperado)
        self.assertIn("Resultado:", proceso.stdout)
        self.assertEqual(proceso.stderr, "")


if __name__ == "__main__":
    unittest.main()
