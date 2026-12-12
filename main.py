"""Write the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Please log in again: for your security we logged you out "
    "mid-sentence, deleted the sentence, and kept the security."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
