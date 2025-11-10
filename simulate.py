import time
from pathlib import Path

SOURCE_ROOT = Path("./devoir2/OneDrive_1_21-10-2025")
DEST_DIR = Path("./logs")
DELAY_BETWEEN_LINES = 0.3

DEST_DIR.mkdir(parents=True, exist_ok=True)
folders = sorted([f for f in SOURCE_ROOT.iterdir() 
                if f.is_dir() and f.name.startswith("log-")])

for folder in folders:
    for src_file in sorted(folder.glob("*.*")):
        dest_file = DEST_DIR / (src_file.stem + ".txt")
        if dest_file.exists():
            dest_file.unlink()
        with open(src_file, "r", encoding="utf-8", errors="ignore") as src
        , \ open(dest_file, "a", encoding="utf-8") as dest:
            for line in src:
                dest.write(line)
                dest.flush()
                time.sleep(DELAY_BETWEEN_LINES)