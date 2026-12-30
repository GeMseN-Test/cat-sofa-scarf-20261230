import os
import shutil
from pathlib import Path

def main():
    # Copy the approved Muse Image 2 picture to the grader output.
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.jpg"
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
