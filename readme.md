# Spell-It-Right

A lightweight CLI spelling practice tool that uses audio playback and spaced repetition.

You hear a word, type the spelling, and the app keeps track of your performance over time to prioritize words you struggle with.

## Features
- Audio-based spelling practice (TTS)
- Persistent attempt history per word
- Evidence based spaced repetition implementation, using levels, for better retention
- Replay word on demand


## Usage

1. Delete `history.py` if present initially, or whenever you want to reset history.

2. Add or remove words in `words.txt` (one word per line, all lowercase):

3. Install dependencies:
```bash
pip install -r requirements.txt
````
4. Run the spelling test:

```bash
python main.py
```


## Project Structure

```
Spell-It-Right/
├── main.py          # Main app: runs the spelling test and selects words using spaced repetition
├── audios.py        # Generates audio for words using TTS
├── history.py       # Maintains attempt history and spaced repetition levels
├── words.txt        # List of words to practice (one per line, lowercase)
├── requirements.txt # Python dependencies
└── history.json     # Attempts history (auto-generated)
```