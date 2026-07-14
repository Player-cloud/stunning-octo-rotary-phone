"""Extract plain text from an uploaded CV PDF.

No Streamlit imports here on purpose — this module should work standalone
so it can be reused in future projects (e.g. the CV/GitHub analyzer).
"""

from io import BytesIO
from pypdf import PdfReader


def extract_cv_text(pdf_bytes: bytes) -> str:
    """Extract text from a PDF given as raw bytes.

    Args:
        pdf_bytes: Raw bytes of the uploaded PDF file.

    Returns:
        Extracted plain text, with pages joined by double newlines.

    Raises:
        ValueError: If no extractable text is found (e.g. a scanned image PDF).
    """
    reader = PdfReader(BytesIO(pdf_bytes))
    pages_text = []

    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            pages_text.append(text.strip())

    full_text = "\n\n".join(pages_text)

    if not full_text.strip():
        raise ValueError(
            "No text could be extracted from this PDF. It may be a scanned "
            "image rather than a text-based PDF. Try exporting your CV as a "
            "PDF directly from Word or Google Docs instead."
        )

    return full_text


if __name__ == "__main__":
    # Quick manual test: python src/cv_parser.py path/to/cv.pdf
    import sys

    if len(sys.argv) != 2:
        print("Usage: python src/cv_parser.py <path-to-cv.pdf>")
        sys.exit(1)

    with open(sys.argv[1], "rb") as f:
        text = extract_cv_text(f.read())

    print(text)
    print(f"\n--- Extracted {len(text)} characters ---")
