"""One sentence that makes a stranger smile.

Writes the winning sentence to /output/entry.txt. The sentence earns its
smile from a small returned kindness: an umbrella that kept going missing
comes home by the door with a stranger's note on the handle.
"""
import os

ENTRY = "My umbrella has gone missing three times this year, and this morning it was leaning by my door again with a note taped to the handle: 'Borrowed it in the rain \u2014 brought it back dry.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
