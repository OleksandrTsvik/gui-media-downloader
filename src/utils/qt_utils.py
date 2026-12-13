from pathlib import Path


def get_stylesheet(dir: Path) -> str:
    styles = []

    for qss_path in dir.glob("*.qss"):
        qss = qss_path.read_text(encoding="utf-8")
        styles.append(qss)

    return "\n".join(styles)
