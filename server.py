"""
MCP Server para producción de radio.

Prototipo con dos herramientas:
1. Descargar audio de videos propios de YouTube (declaraciones,
   conferencias, notas subidas por la propia radio) y convertirlos a mp3.
2. Convertir notas de voz de WhatsApp (.opus / .ogg) a mp3.

Requisitos del sistema (no se instalan con pip):
- ffmpeg  (conversión de audio)
- yt-dlp  (descarga de YouTube) -> se instala con pip, ver requirements.txt

Uso: este archivo se corre como servidor MCP local. Se conecta a
Claude Desktop (o cualquier cliente MCP) agregando su configuración
en el archivo de configuración del cliente. Ver README.md.
"""

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

from mcp.server.mcpserver import MCPServer as FastMCP

# Carpeta donde se guardan todos los audios ya convertidos a mp3.
# Se configura con la variable de entorno RADIO_AUDIO_CARPETA (el paquete
# .mcpb la completa con la carpeta que elige cada usuario al instalar).
# Si no está definida, se usa ~/audios_radio.
CARPETA_SALIDA = Path(
    os.environ.get("RADIO_AUDIO_CARPETA") or (Path.home() / "audios_radio")
).expanduser()
CARPETA_SALIDA.mkdir(parents=True, exist_ok=True)

# yt-dlp: si está instalado como módulo de este Python, se usa ese
# (evita depender de que "yt-dlp" esté en el PATH).
if importlib.util.find_spec("yt_dlp"):
    YT_DLP = [sys.executable, "-m", "yt_dlp"]
else:
    YT_DLP = ["yt-dlp"]

mcp = FastMCP("radio-audio")


@mcp.tool()
def descargar_audio_youtube(url: str, nombre_archivo: str = "", calidad: str = "0") -> str:
    """
    Descarga el audio de un video de YouTube y lo convierte a mp3.

    IMPORTANTE: usar solo con contenido propio o con derechos claros
    (declaraciones, conferencias, notas subidas por la propia radio).
    No usar con contenido de terceros sin autorización.

    Args:
        url: link del video de YouTube.
        nombre_archivo: nombre deseado para el mp3 final, sin extensión.
                         Si se deja vacío, se usa el título del video.
        calidad: calidad del mp3 según --audio-quality de yt-dlp.
                 Escala de "0" (mejor calidad, archivo más grande) a
                 "9" (calidad mínima, archivo más chico). Por defecto "0".
    """
    patron_salida = str(CARPETA_SALIDA / (nombre_archivo or "%(title)s"))

    comando = [
        *YT_DLP,
        "-x",  # extraer solo audio
        "--audio-format", "mp3",
        "--audio-quality", calidad,
        "-o", f"{patron_salida}.%(ext)s",
        url,
    ]

    resultado = subprocess.run(comando, capture_output=True, text=True)

    if resultado.returncode != 0:
        return f"Error al descargar el audio:\n{resultado.stderr[-500:]}"

    return f"Audio descargado y convertido a mp3 en: {CARPETA_SALIDA}"


@mcp.tool()
def convertir_audio_whatsapp(ruta_archivo: str) -> str:
    """
    Convierte una nota de voz de WhatsApp (normalmente .opus u .ogg) a mp3.

    Args:
        ruta_archivo: ruta completa al archivo de audio exportado de WhatsApp.
    """
    origen = Path(ruta_archivo)

    if not origen.exists():
        return f"No se encontró el archivo: {ruta_archivo}"

    destino = CARPETA_SALIDA / f"{origen.stem}.mp3"

    comando = [
        "ffmpeg",
        "-y",  # sobrescribir si ya existe un mp3 con ese nombre
        "-i", str(origen),
        "-codec:a", "libmp3lame",
        "-qscale:a", "2",  # buena calidad, tamaño razonable
        str(destino),
    ]

    resultado = subprocess.run(comando, capture_output=True, text=True)

    if resultado.returncode != 0:
        return f"Error al convertir el audio:\n{resultado.stderr[-500:]}"

    return f"Nota de voz convertida a mp3: {destino}"


@mcp.tool()
def convertir_a_mp3(ruta_archivo: str) -> str:
    """
    Convierte cualquier archivo de audio o video a mp3.
    Útil para formatos que no sean específicamente de WhatsApp
    (por ejemplo, un audio exportado desde otra app o un video corto).

    Args:
        ruta_archivo: ruta completa al archivo a convertir.
    """
    origen = Path(ruta_archivo)

    if not origen.exists():
        return f"No se encontró el archivo: {ruta_archivo}"

    destino = CARPETA_SALIDA / f"{origen.stem}.mp3"

    comando = [
        "ffmpeg",
        "-y",
        "-i", str(origen),
        "-codec:a", "libmp3lame",
        "-qscale:a", "2",
        str(destino),
    ]

    resultado = subprocess.run(comando, capture_output=True, text=True)

    if resultado.returncode != 0:
        return f"Error al convertir el audio:\n{resultado.stderr[-500:]}"

    return f"Audio convertido a mp3: {destino}"


if __name__ == "__main__":
    mcp.run()
