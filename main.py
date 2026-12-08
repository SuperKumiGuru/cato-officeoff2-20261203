# Entry for the One-Sentence Office Joke-Off: a one-liner about the coworker who *is* the documentation.
import os

ENTRY = "The new hire asked where we keep our documentation, and the whole team turned and looked at Dave."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
