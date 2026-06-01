import argparse
import sys
from pathlib import Path
from typing import Optional
from PIL import Image


SUPPORTED = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"}


def convert(input_path: Path, output_path: Optional[Path]) -> Path:
    if input_path.suffix.lower() not in SUPPORTED:
        raise ValueError(f"Unsupported format: {input_path.suffix}")

    if output_path is None:
        output_path = input_path.with_stem(input_path.stem + "_bw")

    with Image.open(input_path) as img:
        img.convert("L").save(output_path)

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Convert color images to black and white."
    )
    parser.add_argument("inputs", nargs="+", metavar="IMAGE", help="Input image file(s)")
    parser.add_argument(
        "-o", "--output",
        metavar="FILE",
        help="Output file (only valid when converting a single image)",
    )
    args = parser.parse_args()

    if args.output and len(args.inputs) > 1:
        parser.error("-o/--output can only be used with a single input file")

    output_arg = Path(args.output) if args.output else None

    if output_arg is not None and not output_arg.parent.exists():
        parser.error(f"Output directory does not exist: {output_arg.parent}")

    errors = []

    for src in args.inputs:
        src_path = Path(src)
        if not src_path.is_file():
            errors.append(f"Not found: {src}")
            continue
        try:
            dest = convert(src_path, output_arg)
            print(f"Converted: {src_path} -> {dest}")
        except Exception as e:
            errors.append(f"{src}: {e}")

    if errors:
        for err in errors:
            print(f"Error: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
