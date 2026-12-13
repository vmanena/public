# Životopis

Zdrojem je [zivotopis.md](zivotopis.md). Po změně Markdownu v hlavní větvi se automaticky vygeneruje PDF.

**Stálý odkaz na PDF:** https://vmanena.github.io/public/cv/cv.pdf

Soubor `cv.pdf` se při každé úpravě přepíše, jeho adresa zůstává stejná. PDF vzniká pomocí Pandocu a XeLaTeXu. Pro české znaky se používá font DejaVu Sans. Chcete-li aktualizovat CV, upravte pouze `zivotopis.md`; `cv.pdf` neupravujte ručně.

**První nastavení:** v repozitáři otevřete **Settings → Pages → Build and deployment → Source** a vyberte **GitHub Actions**. Tento krok je nutný pro přímé nasazení aktuálního PDF a zachování stejné veřejné adresy. Workflow publikuje všechny sledované soubory repozitáře, takže ostatní veřejné materiály zůstanou dostupné. Pokud existující GitHub Pages používá Jekyll k převodu Markdownu na stránky, ověřte před změnou režimu i tyto stránky; nové workflow nasazuje statické soubory přímo bez Jekyll buildu.

Po sloučení sledujte workflow **Generate CV PDF** na záložce Actions. Workflow můžete spustit také ručně (**Run workflow**).
