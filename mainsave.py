import json

file_name = "system.txt"

def save_value():
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(benutzer, f, indent=4, ensure_ascii=False)

def load_value():
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

benutzer = load_value()