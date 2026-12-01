# Standup alibi entry: writes the one-line excuse to /output/entry.txt (no trailing newline)

LINE = "My smart fridge locked itself for a firmware update, auto-ordered 400 lemons, and I spent standup reading its apology note off the door screen."


def main() -> None:
    text = LINE
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert 1 <= len(text) <= 180, "must be 1..180 characters"
    assert text.strip(), "must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
