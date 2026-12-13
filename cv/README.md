# Životopis – Markdown, HTML, PDF a DOCX

Jediným zdrojem je [manena_cv.md](manena_cv.md). GitHub Actions automaticky generuje všechny tři formáty.

- **HTML:** https://vmanena.github.io/public/cv/
- **PDF:** https://vmanena.github.io/public/cv/manena_cv.pdf
- **DOCX:** https://vmanena.github.io/public/cv/manena_cv.docx

HTML je dostupné také jako https://vmanena.github.io/public/cv/manena_cv.html.

Adresy zůstávají při aktualizacích stejné. HTML vytváří Pandoc, PDF WeasyPrint a DOCX Pandoc s následnou úpravou pomocí python-docx.

Vzhled HTML a PDF určuje [style.css](style.css), vzhled Wordu [style_docx.py](style_docx.py). Vygenerované soubory neupravujte ručně.

Workflow lze spustit ručně v Actions → Generate CV HTML, PDF and DOCX. GitHub Pages musí používat jako zdroj GitHub Actions; workflow potřebuje oprávnění zapisovat do repozitáře.

## Hypertextové odkazy

Odkazy v Markdownu zapisujte běžnou syntaxí `[text](https://example.org)`. V HTML zůstávají všechny klikací. Filtr [print-links.lua](print-links.lua) v PDF a DOCX ponechává pouze kontaktní odkazy (telefon, e-mail a manena.info); ostatní převádí na obyčejný text.

## Licence

Technické řešení projektu (skripty, styly, šablony a automatizační workflow) je dostupné pod licencí [WTFPL](https://wtfpl.cz/) (verze 2). Můžete je libovolně používat, kopírovat a upravovat pro vlastní projekty. Úplné znění licence je v souboru [LICENSE](LICENSE). Licence se nevztahuje na osobní údaje obsažené v životopisu ani na použité nástroje třetích stran.
