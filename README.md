# 🍓 Frutinovelas Bot

> Pipeline automatizado para generar episodios virales de frutinovelas para TikTok usando **Gemini AI** + **Kling AI**

## 🎬 ¿Cómo funciona?

```
Gemini AI  →  Guion dramático
    ↓
Kling AI   →  Imagen del personaje (fruta animada)
    ↓
gTTS       →  Voz del diálogo
    ↓
Kling AI   →  Lip-sync (fruta hablando)
    ↓
MoviePy    →  Video final con subtítulos
    ↓
TikTok 🚀
```

## ⚙️ Instalación

```bash
# 1. Clona el repo
git clone https://github.com/angelobotero30-lang/frutinovelas-bot.git
cd frutinovelas-bot

# 2. Instala dependencias
pip install -r requirements.txt

# 3. Configura tus API keys
cp .env.example .env
# Edita .env con tus claves

# 4. ¡Genera tu primer episodio!
python main.py
```

## 🚀 Uso

```bash
# Episodio con tema aleatorio
python main.py

# Episodio 2
python main.py --episodio 2

# Tema personalizado
python main.py --tema "traición en el mercado de frutas"

# Con voces ElevenLabs (más realistas)
python main.py --elevenlabs
```

## 🔑 API Keys necesarias

| API | Gratis | Link |
|-----|--------|------|
| Gemini AI | ✅ Sí | [aistudio.google.com](https://aistudio.google.com) |
| Kling AI | ✅ Tier gratis | [platform.klingai.com](https://platform.klingai.com) |
| ElevenLabs | ✅ Limitado | [elevenlabs.io](https://elevenlabs.io) (opcional) |

## 📁 Estructura

```
frutinovelas-bot/
├── main.py              # Pipeline principal
├── src/
│   ├── guion.py         # Generador de guiones (Gemini)
│   ├── kling.py         # Cliente Kling AI (imágenes + lip-sync)
│   ├── voz.py           # Generador de voces (gTTS / ElevenLabs)
│   └── editor.py        # Ensamblador de video (MoviePy)
├── output/              # Videos generados
├── .env.example         # Plantilla de variables de entorno
└── requirements.txt
```

---
Hecho con 🍓 y mucho drama
