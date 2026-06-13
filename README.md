# Zateplení & vytápění bytového domu (5× byt)

Výpočetní model a report k rekonstrukci řadového cihlového bytového domu:
optimální tloušťka zateplení, porovnání otopných soustav, větrání, elektro.

- **[index.html](index.html)** — přehledná jednostránková prezentace (po nasazení viz Pages níže)
- **[REPORT.md](REPORT.md)** — plný text reportu se zdroji
- **Model (Python):**
  - `inputs.py` — všechny vstupy a odhady (po doměření domu přepiš a pusť znovu)
  - `model.py` — měsíční bilance dle ČSN EN ISO 13790
  - `optimize.py` — optimum tloušťek izolace → `python3 optimize.py`
  - `vytapeni.py` — porovnání soustav (plyn vs. split) → `python3 vytapeni.py`
  - `elektro.py` — odhad potřebného el. příkonu → `python3 elektro.py`

Výstupní grafy se ukládají do `vystupy/`. Závislosti: `numpy`, `matplotlib`.

## Hosting na GitHub Pages

Stránka je samostatný `index.html` (žádný build). Workflow
`.github/workflows/pages.yml` ji nasadí **při každém pushi do `main`**.

Jednorázové zapnutí:

1. Vytvoř repozitář na GitHubu a pushni (viz příkazy v chatu / `DEPLOY.md`).
2. Na GitHubu: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Hotovo — adresa bude `https://<uživatel>.github.io/<repo>/`.

Každý další `git push` web automaticky aktualizuje.
