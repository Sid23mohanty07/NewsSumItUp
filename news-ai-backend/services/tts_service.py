from gtts import gTTS
import uuid
import os

def make_audio(text, lang):
    filename = f"audio_{uuid.uuid4()}.mp3"
    filepath = os.path.join("tts_files", filename)

    if not os.path.exists("tts_files"):
        os.makedirs("tts_files")

    tts = gTTS(text=text, lang=lang)
    tts.save(filepath)

    return filepath
