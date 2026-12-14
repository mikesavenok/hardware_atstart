"""Выгрузка текста PDF EG в текстовые файлы по страницам (PyMuPDF).

Использование: python doc\\eg_pdf_text.py
Результат: output/eg_pages/pNN.txt (папка output/ в .gitignore).
"""
import os

import fitz

PDF = r"C:\Embedded\Artery\EG\Схема\kB.EG-02-rev010.pdf"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "output", "eg_pages")


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    doc = fitz.open(PDF)
    for i, page in enumerate(doc):
        with open(os.path.join(OUT, "p%02d.txt" % (i + 1)), "w", encoding="utf-8") as f:
            f.write(page.get_text())
    print("pages:", len(doc))
    doc.close()


if __name__ == "__main__":
    main()
