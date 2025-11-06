import speech_recognition as sr
from deep_translator import GoogleTranslator
from gtts import gTTS
import playsound
import os
import tempfile

def translate_text(text, dest_lang='en'):
    translated = GoogleTranslator(source='auto', target=dest_lang).translate(text)
    print(f"Translated: {translated}")
    return translated

def recognize_speech(lang='en-US'):
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    print(" Please speak...")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language=lang)
        print(f"Recognized: {text}")
        return text
    except Exception as e:
        print(" Sorry, could not recognize your voice.", e)
        return None

def speak_text(text, lang='en'):
    tts = gTTS(text=text, lang=lang)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
        filename = f.name
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

def main():
    print(" Voice Translator ")
    input_lang = input("Enter input language code (e.g., en for English, hi for Hindi): ").strip()
    output_lang = input("Enter output language code (e.g., en for English, fr for French): ").strip()

    # Add "-IN" for recognition if only two letters are provided
    recog_lang = input_lang + "-IN" if len(input_lang) == 2 else input_lang

    while True:
        print("\n--- Say something (or say 'stop this code' to quit) ---")
        voice_input = recognize_speech(lang=recog_lang)

        if not voice_input:
            continue

        # stop if user says "stop"
        if voice_input.lower().strip() in ["stop this code"]:
            print(" Exiting translator. Goodbye!")
            break

        translation = translate_text(voice_input, dest_lang=output_lang)
        print(" Speaking translation...")
        speak_text(translation, lang=output_lang)

if __name__ == "__main__":
    main()
