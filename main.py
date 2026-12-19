import os

ENTRY = (
    "Sorry, I was early, panicked, went home to check I hadn't "
    "forgotten anything, and forgot to come back."
)


def main() -> None:
    # Kit gate: /output/entry.txt must be 1-140 characters, one line.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
