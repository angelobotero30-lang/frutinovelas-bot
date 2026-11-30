#!/usr/bin/env python3
"""
🍓🎬 FRUTINOVELAS BOT - Pipeline Principal
Genera un episodio completo de frutinovela para TikTok

Uso:
    python main.py                          # Episodio 1 con tema aleatorio
    python main.py --episodio 2             # Episodio 2
    python main.py --tema "traición en el mercado"  # Tema personalizado
    python main.py --elevenlabs             # Usar ElevenLabs para las voces

Requisitos (en .env):
    GEMINI_API_KEY=tu_clave_aqui
    KLING_API_KEY=tu_clave_aqui
    ELEVENLABS_API_KEY=tu_clave_aqui  (opcional)
"""

import os
import sys
import json
import argparse
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

from src.guion import generar_guion
from src.voz import generar_voz
from src.kling import generar_imagen_fruta, lip_sync_fruta, descargar_video
from src.editor import ensamblar_episodio


def validar_env():
    requeridas = ["GEMINI_API_KEY", "KLING_API_KEY"]
    faltantes = [k for k in requeridas if not os.environ.get(k)]
    if faltantes:
        print(f"❌ Faltan variables de entorno: {', '.join(faltantes)}")
        print("   Crea un archivo .env con tus API keys")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="🍓 Frutinovelas Bot")
    parser.add_argument("--episodio", type=int, default=1, help="Número de episodio")
    parser.add_argument("--tema", type=str, default=None, help="Tema del episodio")
    parser.add_argument("--elevenlabs", action="store_true", help="Usar ElevenLabs para voces")
    args = parser.parse_args()

    validar_env()
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    audio_dir = output_dir / "audio"
    audio_dir.mkdir(exist_ok=True)
    video_dir = output_dir / "videos"
    video_dir.mkdir(exist_ok=True)

    print(f"\n🍓 ═══════════════════════════════════════")
    print(f"   FRUTINOVELAS BOT — Episodio {args.episodio}")
    print(f"🍓 ═══════════════════════════════════════\n")

    # ── PASO 1: Generar guion con Gemini ──────────────────────────────────
    print("📝 PASO 1: Generando guion dramático con Gemini AI...")
    guion = generar_guion(tema=args.tema, episodio=args.episodio)
    
    guion_path = output_dir / f"ep{args.episodio}_guion.json"
    with open(guion_path, "w", encoding="utf-8") as f:
        json.dump(guion, f, indent=2, ensure_ascii=False)
    
    print(f"  ✅ Título: {guion['titulo']}")
    print(f"  🎣 Hook: {guion['hook']}")
    print(f"  👥 Personajes: {', '.join(p['nombre'] for p in guion['personajes'])}")
    print(f"  🎬 Escenas: {len(guion['escenas'])}")

    # ── PASO 2: Generar imágenes base de los personajes ───────────────────
    print("\n🎨 PASO 2: Generando personajes con Kling AI...")
    imagenes_personajes = {}
    
    for personaje in guion["personajes"]:
        nombre = personaje["nombre"]
        if nombre not in imagenes_personajes:
            print(f"  🍓 Generando imagen de {nombre}...")
            img_url = generar_imagen_fruta(
                descripcion=f"{personaje['rol']} character, dramatic expression",
                fruta=personaje["fruta"]
            )
            imagenes_personajes[nombre] = img_url
            print(f"  ✅ {nombre} generado")

    # ── PASO 3: Generar voces para cada escena ────────────────────────────
    print("\n🎙️ PASO 3: Generando voces de las frutas...")
    audios_escenas = []
    
    for escena in guion["escenas"]:
        audio_path = str(audio_dir / f"ep{args.episodio}_escena{escena['numero']}.mp3")
        generar_voz(
            texto=escena["dialogo"],
            output_path=audio_path,
            usar_elevenlabs=args.elevenlabs
        )
        audios_escenas.append(audio_path)

    # ── PASO 4: Lip-sync con Kling AI ─────────────────────────────────────
    print("\n🎬 PASO 4: Aplicando lip-sync con Kling AI...")
    escenas_videos = []
    
    for i, escena in enumerate(guion["escenas"]):
        personaje_nombre = escena["personaje"]
        img_url = imagenes_personajes[personaje_nombre]
        audio_path = audios_escenas[i]
        
        print(f"  🎭 Escena {escena['numero']}: {personaje_nombre} — \"{escena['dialogo'][:30]}...\"")
        
        video_url = lip_sync_fruta(video_url=img_url, audio_path=audio_path)
        video_path = str(video_dir / f"ep{args.episodio}_escena{escena['numero']}.mp4")
        descargar_video(video_url, video_path)
        
        escenas_videos.append({
            "video_path": video_path,
            "dialogo": escena["dialogo"],
            "personaje": personaje_nombre
        })

    # ── PASO 5: Ensamblar video final ─────────────────────────────────────
    print("\n✂️  PASO 5: Ensamblando episodio final...")
    output_final = str(output_dir / f"frutinovela_ep{args.episodio}.mp4")
    
    ensamblar_episodio(
        escenas_videos=escenas_videos,
        output_path=output_final,
        titulo=guion["titulo"],
        hook=guion["hook"]
    )

    # ── RESULTADO ─────────────────────────────────────────────────────────
    print(f"\n🎉 ═══════════════════════════════════════")
    print(f"   ¡EPISODIO LISTO!")
    print(f"   📁 {output_final}")
    print(f"   📌 Cliffhanger: {guion['cliffhanger']}")
    print(f"🎉 ═══════════════════════════════════════\n")
    print(f"📱 Listo para subir a TikTok con estos hashtags:")
    print(f"   #frutinovelas #frutasinfieles #telenovela #fyp #parati\n")


if __name__ == "__main__":
    main()
