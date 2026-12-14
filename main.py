import os

ENTRY = "I rang at 7 A.M., you snoozed me nine times and threw me across the room — congrats, you promoted me from alarm clock to floor decor."

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"length {len(text)} out of gate"
    assert text.strip() != "", "only whitespace"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert "http" not in text.lower(), "no links"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("./out", exist_ok=True)
        with open("./out/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
