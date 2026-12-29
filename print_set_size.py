"""Find one whole-inch, full-bleed print size for a set of images."""

import argparse
import math
import re


def positive(text):
    if not re.fullmatch(r"[0-9]{1,9}", text) or int(text) == 0:
        raise argparse.ArgumentTypeError("expected a positive integer up to 9 digits")
    return int(text)


def pair(text, separator, example):
    parts = re.split(separator, text.strip())
    if len(parts) != 2:
        raise argparse.ArgumentTypeError(f"expected two numbers like {example}")
    return tuple(sorted(positive(part.strip()) for part in parts))


def dimensions(text):
    return pair(text, "[xX×]", "3600x5400")


def ratio(text):
    short, long = pair(text, ":", "2:3")
    divisor = math.gcd(short, long)
    return short // divisor, long // divisor


def common_size(images, ppi, aspect):
    """Use parsed short-edge-first dimensions and a reduced aspect ratio."""
    a, b = aspect
    # Each artwork must supply both edges of the final rectangle.
    steps = min(min(w // (a * ppi), h // (b * ppi)) for w, h in images)
    if not steps:
        return None
    return steps * a, steps * b


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", type=dimensions, metavar="WIDTHxHEIGHT",
                        help="pixel dimensions for each image, e.g. 4800x7200 3600x5400")
    parser.add_argument("--ppi", type=positive, default=300, help="pixels per inch (default 300)")
    parser.add_argument("--ratio", type=ratio, default="2:3", help="paper ratio (default 2:3)")
    args = parser.parse_args(argv)
    size = common_size(args.images, args.ppi, args.ratio)
    if size is None:
        print("No shared whole-inch size. Try a lower PPI or a different ratio.")
        return 1
    w, h = size
    print(f"Largest shared size: {w} x {h} in at {args.ppi} PPI")
    print(f"Required after cropping: {w * args.ppi} x {h * args.ppi} px")
    for index, (x, y) in enumerate(args.images, 1):
        # Equal aspect ratios give a retained fraction of 1. Otherwise the
        # longer of the two relative dimensions needs trimming.
        u, v = x * h, y * w
        loss = 100 * (max(u, v) - min(u, v)) / max(u, v)
        print(f"Image {index} estimated crop: {loss:.1f}% of area")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
