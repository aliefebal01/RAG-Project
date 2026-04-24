import json
from pathlib import Path

import pypdf

SLIDES_DIR = Path(__file__).parent.parent / "course_slides"
OUTPUT_FILE = Path(__file__).parent.parent / "data" / "slides.json"


def extract_title(text: str) -> str | None:
    """Return the first non-empty line as the slide title if it looks like a heading."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return None
    first_line = lines[0]
    # Treat as title only if it's short enough to be a heading
    return first_line if len(first_line) <= 120 else None


def extract_slides(pdf_path: Path) -> list[dict]:
    slides = []
    reader = pypdf.PdfReader(pdf_path)
    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        slides.append({
            "filename": pdf_path.name,
            "slide_number": page_num,
            "slide_title": extract_title(text),
            "slide_text": text,
        })
    return slides


def main():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(SLIDES_DIR.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {SLIDES_DIR}")
        return

    all_slides = []
    for pdf_path in pdf_files:
        slides = extract_slides(pdf_path)
        all_slides.extend(slides)
        print(f"{pdf_path.name}: {len(slides)} slides")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_slides, f, indent=2, ensure_ascii=False)

    print(f"\nTotal: {len(all_slides)} slides → {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
