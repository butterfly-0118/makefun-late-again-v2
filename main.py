import os
from pathlib import Path

LINE = "Traffic app rerouted me through a standing ovation for ticket dn5x1-beta."


def late_box():
    g = Path("/output")
    if os.name != "nt" and g.is_dir():
        g.mkdir(parents=True, exist_ok=True)
        return g
    d = Path("output")
    d.mkdir(parents=True, exist_ok=True)
    return d


def dump_excuse():
    (late_box() / "entry.txt").write_text(LINE.strip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    dump_excuse()
