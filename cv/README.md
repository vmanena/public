# Životopis

Zdrojem je [zivotopis.md](zivotopis.md). Po změně Markdownu v hlavní větvi se automaticky vygeneruje PDF.

**Stálý odkaz na PDF:** https://vmanena.github.io/public/cv/cv.pdf

Soubor `cv.pdf` se při každé úpravě přepíše, jeho adresa zůstává stejná. PDF vzniká pomocí Pandocu a XeLaTeXu. Pro české znaky se používá font DejaVu Sans. Chcete-li aktualizovat CV, upravte pouze `zivotopis.md`; `cv.pdf` neupravujte ručně.

Po úpravě sledujte workflow **Generate CV PDF** v GitHub Actions. PDF se publikuje na GitHub Pages ze složky v hlavní větvi podle nastavení repozitáře. Pokud je nastaveno publikování z větve, je třeba ověřit, že Pages používá větev `main` a kořen `/(root)`.
