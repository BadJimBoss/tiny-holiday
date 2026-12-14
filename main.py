from pathlib import Path

ENTRY = (
    "Warm Pocket Day: tuck a coin, candy, or kind note in your pocket "
    "this morning, and give it to someone before sunset."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
