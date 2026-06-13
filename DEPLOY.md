# Nasazení na GitHub Pages — krok za krokem

Repozitář je už inicializovaný a zacommitovaný lokálně. Zbývá ho jen
nahrát na GitHub a zapnout Pages. Web se pak aktualizuje při každém pushi.

## 1. Vytvoř prázdný repozitář na GitHubu

github.com → vpravo nahoře **+** → **New repository**:
- **Name:** např. `bytovy-dum` (cokoliv)
- **Public** (Pages na privátním repu má omezení; data v reportu nejsou citlivá)
- **Nic nezaškrtávej** (žádné README/licence — máme je lokálně)
- **Create repository**

## 2. Připoj a nahraj (v adresáři projektu)

GitHub po vytvoření ukáže URL; dosaď ho:

```bash
git remote add origin https://github.com/<UZIVATEL>/<REPO>.git
git push -u origin main
```

(Při HTTPS pushi vyžaduje GitHub místo hesla **Personal Access Token**:
github.com → Settings → Developer settings → Tokens. Nebo nastav SSH klíč.)

## 3. Zapni Pages

V repozitáři: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
Workflow `.github/workflows/pages.yml` se spustí sám; za ~1 min je web na:

```
https://<UZIVATEL>.github.io/<REPO>/
```

## 4. Další úpravy

Cokoliv změníš a pushneš do `main`, se automaticky propíše na web:

```bash
git add -A && git commit -m "úprava" && git push
```

---

### Alternativa bez Actions (deploy z větve)

Když nechceš workflow: **Settings → Pages → Source: Deploy from a branch
→ Branch: `main` / `(root)`**. Funguje taky a aktualizuje se při pushi
(jen bez logu nasazení). Pak lze soubor `.github/workflows/pages.yml` smazat.

### Vlastní doména (volitelné)

Settings → Pages → Custom domain → zadej doménu a u registrátora nastav
CNAME na `<UZIVATEL>.github.io`.
