"""Entry for make.fun: Your Pillow Texts You at Midnight.

Writes the pillow's midnight text to /output/entry.txt.
No input, no network, no dependencies: one hardcoded line.
"""

import os

LINE = "Please stop whispering your ex's name into me at midnight; I'm memory foam, darling — I remember everything, and I'm telling the mattress."


def check_gate(text):
    # The sealed gate wants 1 to 140 UTF-8 characters, ending in a period.
    assert 1 <= len(text) <= 140, len(text)
    assert text.endswith("."), text[-1]
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(check_gate(LINE))


if __name__ == "__main__":
    main()
