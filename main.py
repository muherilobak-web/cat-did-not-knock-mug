"""Copy the bundled entry image to the output location.

The entry image (entry.png) ships next to this script. Running the
script copies it, byte for byte, to /output/entry.png, creating the
/output directory first if it does not exist yet. Standard library
only, no network access, fully deterministic.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    destination_dir = Path("/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination_dir / "entry.png")


if __name__ == "__main__":
    main()
