import argparse
import subprocess
from pathlib import Path
import pytesseract
from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Tesseract OCR and optionally export .box.")
    parser.add_argument("--image", required=True, type=Path, help="Path to image")
    parser.add_argument("--lang", default="kat", help="Tesseract language code")
    parser.add_argument("--config", default="--oem 1 --psm 6", help="Tesseract config")
    parser.add_argument("--box-out", type=Path, default=None, help="Output prefix for .box (no extension)")
    args = parser.parse_args()

    with Image.open(args.image) as img:
        text = pytesseract.image_to_string(img, lang=args.lang, config=args.config).strip()
    print(text)

    if args.box_out is not None:
        args.box_out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            ["tesseract", str(args.image), str(args.box_out), "-l", args.lang, "batch.nochop", "makebox"],
            check=True,
        )
        print(f"Saved box: {args.box_out}.box")


if __name__ == "__main__":
    main()