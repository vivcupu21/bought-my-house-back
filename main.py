"""Write one short excuse for being late to the grader's output file."""

import os

EXCUSE = (
    "Sorry I'm late — the kid next door knocked to sell me a drawing of "
    "my house, and I couldn't leave till I'd bought it back."
)

assert 1 <= len(EXCUSE) <= 140


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
