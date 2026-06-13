# -*- coding: utf-8 -*-
"""
Hrubý odhad potřebného elektrického výkonu domu po přechodu na all-electric
(5× parapetní split + 5× TČ bojler + bivalentní přímotopy + FVE).

Cíl: s čím jít za distributorem (rezervovaný/hlavní jistič) a jak
dimenzovat jistič bytu a okruhy. NENÍ to projekt elektro — ten dělá
revizní technik/projektant; tohle je sanity-check řádu.

Spuštění: python3 elektro.py
"""

BYTU = 5

# --- přidané spotřebiče na byt (elektrický příkon v kW) ---------------
SPLIT_PEAK = 1.8        # parapetní split v mrazu vč. odtávání (třída ~25–35)
BOJLER_TC_KOMPRESOR = 0.5   # kompresor TČ bojleru za běhu
BOJLER_TC_PATRONA = 2.0     # záložní el. patrona bojleru (jen nouze/rychloohřev)
PRIMOTOP_BIVALENCE = 2.0    # přímotop v ložnici (jen extrémní mráz / výpadek splitu)

# --- stávající domácí spotřeba na byt (už ji přípojka napájí) ---------
# orientační soudobý příkon bytu bez vytápění (varná deska, spotřebiče…)
DOMACI_SOUDOBY = 3.5    # kW/byt (deska 7 kW × soudobost ~0,5)

# --- činitele soudobosti (koincidence) -------------------------------
# Topení je v chladu korelované (mrzne všem) -> vysoká soudobost.
SOUDOBOST_TOPENI = 0.85
# Bojlery běží přes HDO v noci, mimo večerní špičku vaření -> neberou se
# do večerního maxima; pro noční maximum mají vlastní soudobost.
SOUDOBOST_BOJLER_NOC = 0.6
SOUDOBOST_DOMACI = 0.7  # mezi byty navzájem

# --- typické přípojky (3f, 400 V) pro porovnání ----------------------
def kw_3f(amper):
    return 3 * 230 * amper / 1000.0  # kW při 400/230 V, cos φ≈1

PRIPOJKY = {f"3×{a} A": kw_3f(a) for a in (32, 40, 50, 63, 80)}


def vecerni_spicka():
    """Zimní večer: topí splity + běží domácnosti. Bojlery na HDO = mimo."""
    topeni = BYTU * SPLIT_PEAK * SOUDOBOST_TOPENI
    domaci = BYTU * DOMACI_SOUDOBY * SOUDOBOST_DOMACI
    return topeni, domaci, topeni + domaci


def nocni_spicka():
    """Noc/HDO: dohřev bojlerů + utlumené topení, domácnosti tlumené."""
    bojlery = BYTU * BOJLER_TC_PATRONA * SOUDOBOST_BOJLER_NOC
    topeni = BYTU * SPLIT_PEAK * 0.6
    domaci = BYTU * DOMACI_SOUDOBY * 0.3
    return bojlery, topeni, domaci, bojlery + topeni + domaci


def byt_okruhy():
    """Příkon jednoho bytu pro dimenzování jeho jističe (bez HDO posunu)."""
    soucasne = SPLIT_PEAK + BOJLER_TC_KOMPRESOR + DOMACI_SOUDOBY
    s_patronou = SPLIT_PEAK + BOJLER_TC_PATRONA + DOMACI_SOUDOBY
    return soucasne, s_patronou


def main():
    print("=== Přidané all-electric spotřebiče (na byt) ===")
    print(f"  parapetní split (mráz):      {SPLIT_PEAK:.1f} kW")
    print(f"  TČ bojler kompresor:         {BOJLER_TC_KOMPRESOR:.1f} kW "
          f"(patrona {BOJLER_TC_PATRONA:.1f} kW jen nouze)")
    print(f"  přímotop bivalence:          {PRIMOTOP_BIVALENCE:.1f} kW (zřídka)")

    t, d, vec = vecerni_spicka()
    print("\n=== Zimní VEČERNÍ špička domu (rozhoduje hlavní jistič) ===")
    print(f"  topení (5× split, soud. {SOUDOBOST_TOPENI}): {t:.1f} kW")
    print(f"  domácnosti (vaření atd.):              {d:.1f} kW")
    print(f"  -> celkem cca:                         {vec:.1f} kW")

    b, tn, dn, noc = nocni_spicka()
    print("\n=== NOČNÍ špička (HDO dohřev bojlerů) ===")
    print(f"  bojlery (patrony): {b:.1f} + topení {tn:.1f} + domácnosti {dn:.1f} "
          f"= {noc:.1f} kW")

    navrh = max(vec, noc)
    print(f"\n=== NÁVRHOVÝ příkon domu ~ {navrh:.0f} kW "
          f"(+ rezerva 20 % = {navrh*1.2:.0f} kW) ===")

    print("\n  porovnání s běžnými 3f přípojkami:")
    for nazev, kw in PRIPOJKY.items():
        ok = "✓ stačí s rezervou" if kw >= navrh * 1.2 else (
             "~ těsné" if kw >= navrh else "✗ málo")
        print(f"    {nazev:8s} = {kw:5.1f} kW   {ok}")

    so, sp = byt_okruhy()
    print("\n=== Dimenzování jednoho bytu ===")
    print(f"  současný příkon (split+bojler kompresor+domácí): {so:.1f} kW "
          f"-> jistič 3×20 A ({kw_3f(20):.1f} kW) stačí")
    print(f"  s patronou bojleru navíc: {sp:.1f} kW -> 3×25 A ({kw_3f(25):.1f} kW) "
          f"s rezervou (patrona stejně na HDO)")
    print("  okruhy: split vlastní (1f 16 A ~3,7 kW), bojler vlastní s HDO "
          "stykačem, deska 3f.")

    print("\n=== FVE (4–5 kWp) ===")
    print("  střídač ~5 kW; vlastní spotřeba hlavně přes bojlery (denní ohřev).")
    print("  připojení v hlavním rozvaděči domu, sdílení do bytů přes EDC "
          "(Lex OZE 2).")
    print("  zdroj ≤10 kW: zjednodušená registrace u distributora "
          "(rezervovaný výkon dodávky), ne klasické řízení.")


if __name__ == "__main__":
    main()
