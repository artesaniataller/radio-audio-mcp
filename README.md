# 📻 Radio Audio — MCP para producción de radio

Servidor MCP para usar con Claude que resuelve tareas de audio del día a día en una radio:

| Herramienta | Qué hace |
|---|---|
| `convertir_audio_whatsapp` | Convierte notas de voz de WhatsApp (.opus / .ogg) a mp3 |
| `convertir_a_mp3` | Convierte cualquier audio o video a mp3 |
| `descargar_audio_youtube` | Baja el audio de un video **propio** de YouTube y lo pasa a mp3 |

Todos los mp3 quedan en la carpeta que elijas al instalar (por ejemplo, la que usa tu sistema de automatización para importar audios).

> ⚠️ Usá la descarga de YouTube solo con contenido propio o con derechos claros (declaraciones, conferencias, notas subidas por la propia radio).

---

## ⬇️ Instalación rápida (recomendada)

### 1. Instalá los requisitos (una sola vez)

- **Python 3.10 o superior** → https://www.python.org/downloads/
  (en Windows, tildá *"Add Python to PATH"* durante la instalación)
- **ffmpeg** →
  - Windows: `winget install ffmpeg` (o bajalo de https://ffmpeg.org/download.html y agregalo al PATH)
  - Mac: `brew install ffmpeg`
  - Linux: `sudo apt install ffmpeg`
- **Dependencias de Python**, en una terminal:
  ```
  pip install "mcp[cli]" yt-dlp
  ```

### 2. Descargá e instalá el paquete

**[📦 Descargar radio-audio.mcpb](https://github.com/juanmportela-debug/radio-audio-mcp/releases/latest/download/radio-audio.mcpb)**

- Hacé doble clic en el archivo `.mcpb`, **o**
- En Claude Desktop: **Settings → Extensions → Advanced settings → Install Extension…** y elegí el archivo.

Durante la instalación te pide la **carpeta de salida** de los mp3. Listo.

### 3. Usalo

Pedile a Claude, por ejemplo:

> Convertí esta nota de voz a mp3: C:\Users\yo\Downloads\nota.opus

> Bajá el audio de este video de nuestro canal: [link] y guardalo como conferencia-23-08

---

## 🛠️ Instalación manual (para desarrolladores)

```
git clone https://github.com/juanmportela-debug/radio-audio-mcp.git
cd radio-audio-mcp
pip install -r requirements.txt
python server.py
```

Si arranca sin errores, está listo (se corta con Ctrl+C). Después agregalo al archivo de configuración de Claude Desktop:

- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- Mac: `~/Library/Application Support/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "radio-audio": {
      "command": "python",
      "args": ["C:\\ruta\\a\\radio-audio-mcp\\server.py"],
      "env": {
        "RADIO_AUDIO_CARPETA": "C:\\ruta\\a\\tu\\carpeta\\de\\audios"
      }
    }
  }
}
```

`RADIO_AUDIO_CARPETA` es opcional: si no la ponés, los mp3 van a `~/audios_radio`. En Windows, si `python` no funciona, probá con `"command": "py"`.

### Armar el paquete .mcpb

```
npm install -g @anthropic-ai/mcpb
mcpb pack . radio-audio.mcpb
```

Subí el `radio-audio.mcpb` como asset de un **Release** en GitHub (con ese nombre exacto) para que funcione el link de descarga de arriba.

---

## ❓ Problemas comunes

- **"No se encontró ffmpeg"** → ffmpeg no está en el PATH. Reiniciá la PC después de instalarlo.
- **Las herramientas no aparecen en Claude** → revisá que hayas corrido `pip install "mcp[cli]" yt-dlp` con el mismo Python que usa Claude, y reiniciá Claude Desktop.
- **Error al descargar de YouTube** → actualizá yt-dlp: `pip install -U yt-dlp`.

## Próximos pasos

- Listar los últimos videos del canal de la radio (YouTube Data API).
- Renombrar los mp3 con metadata (programa, fecha, locutor).
- Integración con Instagram vía la API oficial de Meta.

---

Hecho por [shuanmaprod](https://github.com/juanmportela-debug) · Licencia MIT
