"""Write the alarm clock's fifth-snooze text to the output entry file."""

import os

LINE = (
    "5th snooze, 7:45. I sent your boss your midnight "
    "'up at six, no excuses' \u2014 and a photo of you drooling. Get up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
