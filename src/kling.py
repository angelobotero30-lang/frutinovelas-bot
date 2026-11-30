"""
🎬 FRUTINOVELAS BOT - Cliente Kling AI
Genera videos animados de frutas hablando con lip-sync
"""

import requests
import time
import os
import base64

KLING_BASE_URL = "https://api.klingai.com/v1"


def _headers():
    return {
        "Authorization": f"Bearer {os.environ['KLING_API_KEY']}",
        "Content-Type": "application/json"
    }


def generar_imagen_fruta(descripcion: str, fruta: str) -> str:
    """
    Genera una imagen base de la fruta con Kling AI (text-to-image).
    Returns: URL de la imagen generada
    """
    payload = {
        "model_name": "kling-v1",
        "prompt": (
            f"3D animated cute {fruta} character with big expressive eyes, "
            f"anthropomorphic, telenovela style, dramatic lighting, "
            f"high quality render, {descripcion}, white background"
        ),
        "negative_prompt": "text, watermark, ugly, deformed",
        "image_count": 1,
        "image_ratio": "9:16",
    }

    res = requests.post(f"{KLING_BASE_URL}/images/generations", json=payload, headers=_headers())
    res.raise_for_status()
    task_id = res.json()["data"]["task_id"]

    # Polling hasta que esté lista
    return _esperar_imagen(task_id)


def _esperar_imagen(task_id: str, timeout: int = 120) -> str:
    """Espera y retorna la URL de la imagen generada."""
    inicio = time.time()
    while time.time() - inicio < timeout:
        res = requests.get(f"{KLING_BASE_URL}/images/generations/{task_id}", headers=_headers())
        data = res.json()["data"]
        status = data.get("task_status")

        if status == "succeed":
            return data["task_result"]["images"][0]["url"]
        elif status == "failed":
            raise Exception(f"❌ Kling falló al generar imagen: {data}")
        
        print(f"  ⏳ Generando imagen... ({int(time.time()-inicio)}s)")
        time.sleep(5)
    
    raise TimeoutError("⏰ Tiempo de espera agotado para generar imagen")


def lip_sync_fruta(video_url: str, audio_path: str) -> str:
    """
    Aplica lip-sync a un video de fruta con un audio dado.
    
    Args:
        video_url: URL del video base de la fruta
        audio_path: ruta local al archivo de audio (.mp3)
    
    Returns: URL del video con lip-sync
    """
    # Leer y encodear el audio en base64
    with open(audio_path, "rb") as f:
        audio_b64 = base64.b64encode(f.read()).decode("utf-8")

    payload = {
        "input": {
            "video_url": video_url,
            "mode": "audio2video",
            "audio_type": "file",
            "audio_file": audio_b64
        }
    }

    res = requests.post(f"{KLING_BASE_URL}/videos/lip-sync", json=payload, headers=_headers())
    res.raise_for_status()
    task_id = res.json()["data"]["task_id"]
    print(f"  🎬 Lip-sync iniciado (task: {task_id})")

    return _esperar_video_lipsync(task_id)


def _esperar_video_lipsync(task_id: str, timeout: int = 300) -> str:
    """Espera y retorna la URL del video con lip-sync."""
    inicio = time.time()
    while time.time() - inicio < timeout:
        res = requests.get(f"{KLING_BASE_URL}/videos/lip-sync/{task_id}", headers=_headers())
        data = res.json()["data"]
        status = data.get("task_status")

        if status == "succeed":
            return data["task_result"]["videos"][0]["url"]
        elif status == "failed":
            raise Exception(f"❌ Kling lip-sync falló: {data}")
        
        print(f"  ⏳ Procesando lip-sync... ({int(time.time()-inicio)}s)")
        time.sleep(8)
    
    raise TimeoutError("⏰ Tiempo de espera agotado para lip-sync")


def descargar_video(url: str, path: str):
    """Descarga un video desde una URL a un archivo local."""
    res = requests.get(url, stream=True)
    res.raise_for_status()
    with open(path, "wb") as f:
        for chunk in res.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"  ✅ Video descargado: {path}")
