"""
🍓 FRUTINOVELAS BOT - Generador de Guiones
Usa Gemini AI para generar guiones dramáticos de frutinovelas
"""

import google.generativeai as genai
import json
import os

def generar_guion(tema: str = None, episodio: int = 1) -> dict:
    """
    Genera un guion completo de frutinovela con Gemini AI.
    
    Returns:
        dict con titulo, personajes, escenas
    """
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = f"""
Eres el escritor más dramático de telenovelas de frutas del mundo.
Crea el guion del Episodio {episodio} de una frutinovela viral para TikTok.

{"Tema especial: " + tema if tema else "Inventa un tema dramático con traición, celos o secretos."}

REGLAS:
- El gancho del primer segundo debe ser EXPLOSIVO (algo que nadie espera)
- Máximo 4 escenas cortas (cada escena = 5-8 segundos de video)
- Personajes: frutas con nombres hispanos (Strawberry → "Fresa Valentina", Banana → "Banana Rodrigo", etc.)
- Diálogo ultra dramático, corto e impactante
- Termina con un cliffhanger brutal

Responde SOLO con este JSON (sin markdown):
{{
  "titulo": "título dramático del episodio",
  "hook": "frase de gancho para el primer frame (máx 10 palabras)",
  "personajes": [
    {{"nombre": "Nombre Fruta", "fruta": "tipo de fruta", "rol": "protagonista/antagonista/etc"}}
  ],
  "escenas": [
    {{
      "numero": 1,
      "personaje": "Nombre Fruta",
      "dialogo": "lo que dice (máx 15 palabras)",
      "emocion": "enojada/triste/sorprendida/celosa/etc",
      "descripcion_visual": "cómo se ve la escena"
    }}
  ],
  "cliffhanger": "frase final que deja al espectador en suspenso"
}}
"""

    response = model.generate_content(prompt)
    texto = response.text.strip()
    
    # Limpiar markdown si lo hay
    if texto.startswith("```"):
        texto = texto.split("```")[1]
        if texto.startswith("json"):
            texto = texto[4:]
    
    guion = json.loads(texto)
    return guion


if __name__ == "__main__":
    print("🍓 Generando guion de frutinovela...")
    guion = generar_guion(episodio=1)
    print(json.dumps(guion, indent=2, ensure_ascii=False))
