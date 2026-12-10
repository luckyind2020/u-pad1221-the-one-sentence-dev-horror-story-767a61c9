from pathlib import Path


def load_entry() -> str:
    return Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()


def validate(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.endswith((".", "!", "?")) or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = validate(load_entry())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
