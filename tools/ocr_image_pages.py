#!/usr/bin/env python3
"""OCR selected image-only PDF pages and write the text with page markers.

This tool is optional: it needs `pypdfium2` and `rapidocr-onnxruntime`, which
are not in the default test environment. It renders each page at a chosen
resolution and keeps only OCR lines with a confidence of at least
`--min-score`. The output keeps the `===== PDFPAGE N =====` marker used by
`tools/verify_values.py`.

Example:
    python3 tools/ocr_image_pages.py --pdf source.pdf --pages 185-187 \
        --output .verify/text/ocr/card.txt
"""
import argparse
import sys

try:
    import numpy as np
    import pypdfium2 as pdfium
    from rapidocr_onnxruntime import RapidOCR
except ImportError as exc:
    raise SystemExit(
        "ocr_image_pages.py needs the OCR packages, which are not "
        "installed here (%s). Install them with:\n"
        "    pip install -r requirements.txt\n"
        "(requirements.txt pins rapidocr-onnxruntime, pypdfium2 and "
        "numpy to the exact versions this repository is verified "
        "against)." % exc
    ) from exc


def parse_pages(spec):
    pages = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start, end = part.split("-", 1)
            pages.update(range(int(start), int(end) + 1))
        else:
            pages.add(int(part))
    return sorted(pages)


def main():
    parser = argparse.ArgumentParser(description="OCR image-only PDF pages")
    parser.add_argument("--pdf", required=True)
    parser.add_argument("--pages", required=True, help="e.g. 383 or 185-187")
    parser.add_argument("--output", required=True)
    parser.add_argument("--dpi", type=int, default=300)
    parser.add_argument("--min-score", type=float, default=0.5)
    parser.add_argument("--check-imports", action="store_true",
                        help="only prove the OCR packages import; "
                             "exit 0 without reading --pdf")
    args = parser.parse_args()
    if args.check_imports:
        print("OCR packages import OK (numpy, pypdfium2, "
              "rapidocr_onnxruntime)")
        return 0

    document = pdfium.PdfDocument(args.pdf)
    engine = RapidOCR()
    blocks = []
    for page_number in parse_pages(args.pages):
        if page_number < 1 or page_number > len(document):
            print("page " + str(page_number) + " is outside the PDF",
                  file=sys.stderr)
            return 2
        page = document[page_number - 1]
        image = np.asarray(page.render(scale=args.dpi / 72.0).to_pil())
        result, _ = engine(image)
        lines = []
        for item in result or []:
            text = item[1]
            score = float(item[2])
            if score >= args.min_score:
                lines.append(text)
        blocks.append("===== PDFPAGE " + str(page_number) + " =====")
        blocks.extend(lines)
        print("page " + str(page_number) + ": " + str(len(lines)) + " lines")

    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write("\n".join(blocks) + "\n")
    print("wrote " + args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
