"""
🎙️ FRUTINOVELAS BOT - Generador de Voces
Convierte los diálogos de las frutas en audio usando gTTS (gratis)
o ElevenLabs (premium, más realista)
"""

import os
from gtts import gTTS


# Mapa de emociones a velocidad de voz (gTTS no soporta emociones, 
# pero lo dejamos preparado para ElevenLabs)
VELOCIDAD_POR_EMOCION = {
    "enojada": "fast",
    "triste": "slow",
    "sorprendida": "fast",
    "celosa": "normal",
    "desesperada": "fast",
    "seductora": "slow",
    "default": "normal"
}


def generar_voz_gtts(texto: str, output_path: str, lang: str = "es") -> str:
    """
    Genera audio con gTTS (Google Text-to-Speech) - GRATIS.
    
    Args:
        texto: diálogo de la fruta
        output_path: donde guardar el .mp3
        lang: idioma (es = español)
    
    Returns: ruta del archivo generado
    """
    tts = gTTS(text=texto, lang=lang, slow=False)
    tts.save(output_path)
    print(f"  🎙️ Audio generado: {output_path}")
    return output_path


def generar_voz_elevenlabs(texto: str, output_path: str, voice_id: str = "21m00Tcm4TlvDq8ikWAM") -> str:
    """
    Genera audio con ElevenLabs (voz más realista).
    Requiere: pip install elevenlabs
    
    Args:
        texto: diálogo de la fruta
        output_path: donde guardar el .mp3
        voice_id: ID de la voz en ElevenLabs (default: Rachel)
    
    Returns: ruta del archivo generado
    """
    from elevenlabs.client import ElevenLabs
    from elevenlabs import save

    client = ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])
    audio = client.generate(
        text=texto,
        voice=voice_id,
        model="eleven_multilingual_v2"
    )
    save(audio, output_path)
    print(f"  🎙️ Audio ElevenLabs generado: {output_path}")
    return output_path


def generar_voz(texto: str, output_path: str, usar_elevenlabs: bool = False) -> str:
    """
    Genera voz usando ElevenLabs si está disponible, sino gTTS gratis.
    """
    if usar_elevenlabs and os.environ.get("ELEVENLABS_API_KEY"):
        return generar_voz_elevenlabs(texto, output_path)
    return generar_voz_gtts(texto, output_path)
