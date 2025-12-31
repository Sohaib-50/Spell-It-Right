from pathlib import Path

WORDS_FILE = Path("words.txt")

if not WORDS_FILE.exists():
    raise FileNotFoundError("words.txt not found")

with open(WORDS_FILE, "r") as f:
    words =  [
        line.strip().lower()
        for line in f
        if line.strip()
    ]
