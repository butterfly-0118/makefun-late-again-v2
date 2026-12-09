"""Write one competition line to entry.txt."""
from pathlib import Path

LINE = "Sorry I am late—my shadow filed a Jira and refused to clock in until the standup summarized the summary."


def out_dir() -> Path:
    g = Path("/output")
    if g.is_dir():
        g.mkdir(parents=True, exist_ok=True)
        return g
    p = Path("output")
    p.mkdir(parents=True, exist_ok=True)
    return p


def main() -> None:
    (out_dir() / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

