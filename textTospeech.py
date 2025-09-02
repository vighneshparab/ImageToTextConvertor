from PIL import Image
import pytesseract
from gtts import gTTS
import os
import tempfile
import langdetect

# Load image and extract text using pytesseract
image_path = "textTospeech.png"
image = Image.open(image_path)
extracted_text = pytesseract.image_to_string(image).strip()

if not extracted_text:
    print("No text detected in the image.")
else:
    print("Detected Text:\n", extracted_text)

    # Detect language (optional: use try-except in case detection fails)
    try:
        detected_lang = langdetect.detect(extracted_text)
    except:
        detected_lang = 'en'  # fallback to English if detection fails

    # Convert to speech using gTTS with slow=False for natural tone
    tts = gTTS(text=extracted_text, lang=detected_lang, slow=False)

    # Use a temporary file for cleaner execution
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
        tts.save(temp_audio.name)
        audio_path = temp_audio.name

    # Play audio (platform-specific)
    if os.name == 'nt':  # Windows
        os.system(f"start {audio_path}")
    elif os.name == 'posix':  # macOS/Linux
        if os.uname().sysname == 'Darwin':
            os.system(f"afplay {audio_path}")
        else:
            os.system(f"xdg-open {audio_path}")
