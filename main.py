"""The Cat Clearly Did Not Knock Over That Mug.

Writes the entry image (1024x1024 JPEG, under 1 MiB) to /output/entry.png.
The picture: a plump grey cat in a tiny bow tie sits bolt upright beside a
freshly knocked-over red coffee mug, huge innocent eyes on the camera, while
coffee paw prints lead from the spill straight to its stained paw.
Caption: NEVER SEEN THAT MUG.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"


def main() -> None:
    size = os.path.getsize(SOURCE)
    if size > 1_048_576:  # gate: at most 1 MiB
        raise SystemExit(f"entry image too large: {size} bytes")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({size} bytes)")


if __name__ == "__main__":
    main()
