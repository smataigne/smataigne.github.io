from pathlib import Path

import fitz

pdf_path = Path(__file__).resolve().parent / "AssemblePlots2.pdf"
pdf = fitz.open(pdf_path)

for page_number, page in enumerate(pdf):
    svg = page.get_svg_image()
    output = pdf_path.with_name(f"AssemblePlots2.svg")

    with open(output, "w", encoding="utf-8") as file:
        file.write(svg)

pdf.close()