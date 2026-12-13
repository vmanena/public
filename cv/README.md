# Životopis – Markdown, HTML a PDF

Jediným zdrojem je [zivotopis.md](zivotopis.md). Kdykoli jej upravíte v hlavní větvi `main`, GitHub Actions vytvoří HTML i PDF.

- **HTML (veřejná stránka):** https://vmanena.github.io/public/cv/
- **PDF (ke stažení):** https://vmanena.github.io/public/cv/cv.pdf

Obě adresy zůstávají při aktualizacích stejné. Běžné Markdown odkazy se převádějí na klikací odkazy v HTML i PDF. Vzhled webu upravíte v [style.css](style.css). HTML je responzivní a obsahuje tiskový styl.

HTML vytváří Pandoc, PDF Pandoc + XeLaTeX. Pro české znaky v PDF se používá DejaVu Sans. Vygenerované soubory `index.html` a `cv.pdf` neupravujte ručně.

## První spuštění

V repozitáři nastavte **Settings → Pages → Build and deployment → Source → GitHub Actions**. Poté sloučte připravený pull request a v **Actions → Generate CV HTML and PDF** zkontrolujte první běh (lze spustit i ručně přes **Run workflow**).

Pozor: nové workflow publikuje soubory repozitáře přímo. Pokud některé stávající stránky používají Jekyll k převodu Markdownu na HTML, bude nutné před změnou Pages nastavení ověřit jejich kompatibilitu. Workflow potřebuje povolené zapisování do repozitáře (nastavení **Settings → Actions → General → Workflow permissions**), protože commitne aktualizované PDF a HTML.
