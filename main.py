"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up two hours late.
"""

import os

ENTRY = (
    "Sorry, boss, just woke up. Accidentally set my alarm for 7:00pm, "
    "dreamed I was already presenting, then woke up hugging my laptop "
    "like a pillow!"
)

# Gate: 1-180 characters; task brief: 25 words max.
assert 1 <= len(ENTRY) <= 180
assert len(ENTRY.split()) <= 25


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
