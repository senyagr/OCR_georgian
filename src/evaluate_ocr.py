import argparse
from difflib import SequenceMatcher
from pathlib import Path
import cv2
import pytesseract


def cer_ratio(pred: str, target: str) -> float:
    if not target:
        return 0.0
    sim = SequenceMatcher(None, target, pred).ratio()
    return round(1.0 - sim, 4)


def run_tesseract(image_path: Path, lang: str, config: str, preprocess: bool) -> str:
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Cannot read image: {image_path}")

    if preprocess:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, processed = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    else:
        processed = img

    return pytesseract.image_to_string(processed, lang=lang, config=config).strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare Tesseract OCR raw vs preprocessed.")
    parser.add_argument("--image", required=True, type=Path)
    parser.add_argument("--gt", type=Path, default=None, help="Path to ground-truth .txt")
    parser.add_argument("--lang", default="kat")
    parser.add_argument("--config", default="--oem 1 --psm 6")
    args = parser.parse_args()

    raw_text = run_tesseract(args.image, args.lang, args.config, preprocess=False)
    otsu_text = run_tesseract(args.image, args.lang, args.config, preprocess=True)

    print("RAW: ", repr(raw_text))
    print("OTSU:", repr(otsu_text))

    if args.gt and args.gt.exists():
        gt = args.gt.read_text(encoding="utf-8").strip()
        print("RAW approx error: ", cer_ratio(raw_text, gt))
        print("OTSU approx error:", cer_ratio(otsu_text, gt))


if __name__ == "__main__":
    main()