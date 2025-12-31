import os
from gtts import gTTS

AUDIO_DIR = "words_audios"

def create_audio(word: str):
    """Create an MP3 file for the word if it doesn't exist"""
    if not os.path.exists(AUDIO_DIR):
        os.makedirs(AUDIO_DIR)
    file_path = os.path.join(AUDIO_DIR, f"{word}.mp3")
    if not os.path.isfile(file_path):
        tts = gTTS(text=word, lang='en', slow=False)
        tts.save(file_path)
    return file_path

def main():
    from words import words
    for word in words:
        create_audio(word)
        print(f"Created audio for: {word}")

if __name__ == "__main__":
    main()
