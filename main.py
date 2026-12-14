"""One line to your boss you'd never send."""

from pathlib import Path

LINE = (
    "Per my last email, final_v7_REAL_FINAL2 was done at 6 p.m. Friday; "
    "your 'quick question' just renamed my weekend 'alignment.'"
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
