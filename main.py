"""One bowl, five minutes, high protein: writes the snack to /output/entry.txt."""
from pathlib import Path

LINE = (
    "Greek yogurt, whey, frozen berries, crushed walnuts: 38g protein, "
    "five minutes, one bowl - cheesecake that lifts."
)
assert 1 <= len(LINE) <= 160, len(LINE)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
