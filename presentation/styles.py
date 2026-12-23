# =============================================================================
# PROYECTO       : Agente de chat de Duda Razonable
# ARCHIVO        : styles.py
# COMPONENTE     : Presentación / estilos
# OBJETIVO       : Centralizar la paleta y las fuentes de la interfaz.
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
# ENTRADAS       : Ninguna
# SALIDAS        : Constantes visuales
# DEPENDENCIAS   : Ninguna
# RESTRICCIONES  : Sin widgets ni efectos al importar
#
# HISTORIAL DE MODIFICACIONES
# -----------------------------------------------------------------------------
# Fecha       Versión   Autor        Descripción
# 2026-12-23  0.1.0     Claude Code  Creación inicial del componente.
# =============================================================================
"""Paleta y tipografía comunes: único lugar que se edita para ajustar el diseño.

Tk sustituye Segoe UI por una fuente disponible si el sistema no la tiene.
"""

AZUL = "#12355B"
AZUL_ACTIVO = "#1D4E89"
AZUL_SUAVE = "#D6E2F0"
AZUL_APAGADO = "#3F5C7D"
BLANCO = "#FFFFFF"
GRIS_FONDO = "#F3F5F8"
GRIS_CONTROL = "#E6EAEF"
GRIS_BORDE = "#CBD3DD"
TEXTO = "#1F2933"
TEXTO_SECUNDARIO = "#52606D"

FUENTE = ("Segoe UI", 10)
FUENTE_PEQUENA = ("Segoe UI", 9)
FUENTE_NEGRITA = ("Segoe UI", 10, "bold")
FUENTE_SUBTITULO = ("Segoe UI", 13, "bold")
FUENTE_TITULO = ("Segoe UI", 16, "bold")
