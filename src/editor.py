"""
🎞️ FRUTINOVELAS BOT - Editor de Video
Ensambla las escenas en un video final vertical con subtítulos para TikTok
Requiere: pip install moviepy
"""

import os
import requests
import tempfile
from pathlib import Path

try:
    from moviepy.editor import (
        VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip,
        concatenate_videoclips, ColorClip
    )
    MOVIEPY_OK = True
except ImportError:
    MOVIEPY_OK = False
    print("⚠️  moviepy no instalado. Instala con: pip install moviepy")


def descargar_video_temp(url: str) -> str:
    """Descarga un video a un archivo temporal y retorna la ruta."""
    tmp = tempfile.NamedTemporaryFile(suffix=".mp4", delete=False)
    res = requests.get(url, stream=True)
    res.raise_for_status()
    for chunk in res.iter_content(8192):
        tmp.write(chunk)
    tmp.close()
    return tmp.name


def agregar_subtitulo(clip, texto: str, duracion: float):
    """Agrega subtítulo animado al clip al estilo TikTok."""
    if not MOVIEPY_OK:
        return clip

    txt = TextClip(
        texto,
        fontsize=52,
        color="white",
        stroke_color="black",
        stroke_width=3,
        font="Arial-Bold",
        method="caption",
        size=(clip.w - 60, None),
        align="center"
    ).set_duration(duracion).set_position(("center", 0.75), relative=True)

    return CompositeVideoClip([clip, txt])


def ensamblar_episodio(escenas_videos: list, output_path: str, titulo: str, hook: str) -> str:
    """
    Ensambla todas las escenas en un video final vertical.
    
    Args:
        escenas_videos: lista de dicts con {video_path, dialogo, personaje}
        output_path: donde guardar el video final
        titulo: título del episodio
        hook: frase de gancho para el primer frame
    
    Returns: ruta del video final
    """
    if not MOVIEPY_OK:
        raise ImportError("Instala moviepy: pip install moviepy")

    clips = []

    # Frame de gancho inicial (2 segundos)
    hook_clip = ColorClip(size=(1080, 1920), color=(0, 0, 0), duration=2)
    hook_txt = TextClip(
        f"🍓 {hook}",
        fontsize=64,
        color="yellow",
        stroke_color="red",
        stroke_width=4,
        font="Arial-Bold",
        method="caption",
        size=(1000, None),
        align="center"
    ).set_duration(2).set_position("center")
    hook_clip = CompositeVideoClip([hook_clip, hook_txt])
    clips.append(hook_clip)

    # Escenas
    for escena in escenas_videos:
        clip = VideoFileClip(escena["video_path"])
        
        # Asegurar formato vertical 9:16
        if clip.w / clip.h < 9 / 16:
            # Agregar barras negras
            bg = ColorClip(size=(1080, 1920), color=(0, 0, 0), duration=clip.duration)
            clip = clip.resize(width=1080).set_position("center")
            clip = CompositeVideoClip([bg, clip])
        
        # Subtítulo con nombre del personaje y diálogo
        texto_sub = f"{escena['personaje']}:\n\"{escena['dialogo']}\""
        clip = agregar_subtitulo(clip, texto_sub, clip.duration)
        clips.append(clip)

    # Unir todo
    video_final = concatenate_videoclips(clips, method="compose")
    
    # Exportar
    video_final.write_videofile(
        output_path,
        fps=30,
        codec="libx264",
        audio_codec="aac",
        preset="fast"
    )

    print(f"  ✅ Video final exportado: {output_path}")
    return output_path
