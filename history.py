import json
from datetime import datetime
from pathlib import Path
from typing import List

HISTORY_FILE = Path("history.json")

def load_history():
    if HISTORY_FILE.exists():
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def record_attempt(word: str, is_pass: bool, history: List | None=None):
    """
    Record an attempt for a word.
    passed: True if correct, False if incorrect
    """
    history = history or load_history()
    entry = history.get(word, {
        "attempts": [],
        "last_attempt": None,
        "level": 1,
    })
    
    entry["last_attempt"] = datetime.now().isoformat()
    if is_pass:
        entry["attempts"].append(1)
        entry["level"] = min(entry["level"] + 1, 4)
    else:
        entry["attempts"].append(0)
        entry["level"] = 1
        
    
    history[word] = entry
    save_history(history)

    return history


# def display_history(word:)