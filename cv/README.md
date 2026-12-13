# Životopis – Markdown, HTML, PDF a DOCX

Jediným zdrojem je [manena_cv.md](manena_cv.md). GitHub Actions automaticky generuje všechny tři formáty.

- **HTML:** https://vmanena.github.io/public/cv/
- **PDF:** https://vmanena.github.io/public/cv/manena_cv.pdf
- **DOCX:** https://vmanena.github.io/public/cv/manena_cv.docx

HTML je dostupné také jako https://vmanena.github.io/public/cv/manena_cv.html. Původní adresa PDF (`cv.pdf`) zůstává funkční.

Adresy zůstávají při aktualizacích stejné. HTML vytváří Pandoc, PDF WeasyPrint a DOCX Pandoc s následnou úpravou pomocí python-docx.

Vzhled HTML a PDF určuje [style.css](style.css), vzhled Wordu [style_docx.py](style_docx.py). Vygenerované soubory neupravujte ručně.

Workflow lze spustit ručně v Actions → Generate CV HTML, PDF and DOCX. GitHub Pages musí používat jako zdroj GitHub Actions; workflow potřebuje oprávnění zapisovat do repozitáře.
