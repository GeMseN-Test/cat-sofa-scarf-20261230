import os
import shutil
from pathlib import Path

def main():
    # Copy the approved Muse Image 2 picture to the grader output.
    # The gate reads /output/entry.png (JPEG content is allowed, max 1024x1024).
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    # Only the copied file gets chmod; the grader owns the output folder.
    os.chmod(target, 0o644)

if __name__ == "__main__":
    main()
