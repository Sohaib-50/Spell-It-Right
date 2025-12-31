import random
import os
import pygame
from words import words
from history import load_history, record_attempt
from audios import create_audio, AUDIO_DIR

def play_audio(file_path):
    pygame.mixer.init()
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

def select_spaced_repitition_words(words, count):
    attempts_history = load_history()

    LEVEL_WEIGHTS = {
        1: 5.0,
        2: 3.0,
        3: 1.5,
        4: 0.5
    }
 
    word_weights = {
        word: LEVEL_WEIGHTS.get(attempts_history.get(word, {}).get("level", 1))
        for word in words
    }

    selected_words = []
    while len(selected_words) < min(count, len(words)):
        choice = random.choices(
            population=list(word_weights.keys()),
            weights=list(word_weights.values()),
            k=1
        )[0]
        word_weights.pop(choice)
        selected_words.append(choice)

    return selected_words


def spelling_test():
    selected_words = select_spaced_repitition_words(words, count=7)
    for word in selected_words:
        audio_file = os.path.join(AUDIO_DIR, f"{word}.mp3")
        if not os.path.exists(audio_file):
            audio_file = create_audio(word)
        
        print("\nListen to the word and type the spelling (enter nothing to hear the word again)")
        play_audio(audio_file)
        
        while not (user_input := input("Spelling: ").strip().lower()):
            print('Replaying word')
            play_audio(audio_file)

        if user_input == word.lower():
            print("✅ Correct!")
            record_attempt(word, True)
        else:
            print(f"❌ Wrong! Correct spelling is: {word}")
            record_attempt(word, False)
        
        print()

if __name__ == "__main__":
    spelling_test()
