"""Loaf Achieved — entry image for make.fun bounty
u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.

Image prompt (warm 3D animated-film style, square): a tiny earnest
kitchen robot dusted head-to-toe in white flour — apron and round face
coated white — one glowing eye squinting with pride, hoisting high with
both small arms a wooden board bearing a hilariously lopsided sourdough
loaf that sags and leans like it might slide off the board; warm,
inviting, uncluttered home kitchen, soft golden morning light.

Choices: charm first (blushing flour-dusted face, proud squint), comedy
second (the loaf drooping off the board's edge), clarity always (one
big centred silhouette, no text, background kept soft and sparse). The
generated 1600x1600 PNG was downscaled to 1024x1024 and palette-
quantized to stay under 1 MiB without visible quality loss.

Running this file copies entry.png (resolved relative to this file) to
/output/entry.png, creating /output if needed and tolerating failure.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, output_dir / "entry.png")
        print(f"copied {source} -> {output_dir / 'entry.png'}")
    except OSError as exc:
        print(f"could not write /output/entry.png: {exc}")


if __name__ == "__main__":
    main()
