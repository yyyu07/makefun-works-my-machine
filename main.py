#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse."""

LINE = (
    "Confession: I never actually ran the code, I just vibed with the syntax, "
    "hallucinated a green checkmark, and wrote 'works on my machine' because "
    "'works in my imagination' felt too honest for a README."
)

assert len(LINE) <= 280, f"line too long: {len(LINE)} chars"


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
