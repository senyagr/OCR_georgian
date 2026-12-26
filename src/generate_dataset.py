import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate synthetic Georgian text image and label.")
    parser.add_argument("--font", required=True, type=Path, help="Path to .ttf font file")
    parser.add_argument("--text", default="გამარჯობა მსოფლიო", help="Text to render")
    parser.add_argument("--font-size", type=int, default=40, help="Font size in px")
    parser.add_argument("--out-dir", type=Path, default=Path("outputs"), help="Output directory")
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype(str(args.font), args.font_size)

    dummy_img = Image.new("RGB", (1, 1))
    draw = ImageDraw.Draw(dummy_img)
    bbox = draw.textbbox((0, 0), args.text, font=font)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]

    image = Image.new("RGB", (width + 20, height + 20), color=(255, 255, 255))
    draw = ImageDraw.Draw(image)
    draw.text((10 - bbox[0], 10 - bbox[1]), args.text, font=font, fill=(0, 0, 0))

    image_path = args.out_dir / "test_image.png"
    text_path = args.out_dir / "test_image.txt"

    image.save(image_path)
    text_path.write_text(args.text, encoding="utf-8")
    print(f"Saved: {image_path} and {text_path}")


if __name__ == "__main__":
    main()