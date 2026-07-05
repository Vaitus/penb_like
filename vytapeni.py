# -*- coding: utf-8 -*-
"""
Porovnání otopných soustav po zateplení (18 cm fasáda / 24 cm střecha):

  A) 5× plynový kondenzační kombi kotel + radiátory (původní plán)
  B) 5× split (TČ vzduch-vzduch) + elektrický bojler na TUV
     + malé el. přímotopy v ložnicích

NPV za 30 let: investice + obnova zařízení + palivo + stálé platby.
Spuštění: python3 vytapeni.py  ->  konzole + vystupy/vytapeni.png
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import inputs as inp
import model

VYSTUPY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vystupy")
BYTU = 5

# potřeba tepla po doporučeném zateplení (celý dům, kWh/rok)
Q_TOPENI = model.potreba_tepla(18, 24, 20)
Q_TUV = 1800.0 * BYTU      # kWh tepla/rok, ODHAD ~2 osoby/byt

# ceny energií (Kč/kWh, vč. DPH; citlivost níže)
CENA_PLYN = 2.60
CENA_EL_NT = 4.50          # D57d nízký tarif (20 h/den), úroveň 2026

# --- soustava A: plyn ------------------------------------------------
A_INV = 150_000 * BYTU       # kotel 55k + spalinovka 20k + radiátory a rozvody 75k
A_OBNOVA = [(17, 45_000 * BYTU)]          # výměna kotlů
A_FIX = (3_000 + 2_000) * BYTU            # stálé platby plyn + servis/revize, Kč/rok
A_UC_TOPENI = 0.88
A_UC_TUV = 0.80

# --- soustava B: split + el. bojler ----------------------------------
B_INV = 80_000 * BYTU        # split 45k + bojler 18k + panely 8k + elektro 9k
B_OBNOVA = [(13, 40_000 * BYTU), (15, 15_000 * BYTU), (26, 40_000 * BYTU)]
B_FIX = (800 + 1_200) * BYTU              # servis splitů + vyšší jistič, Kč/rok
B_SCOP = 3.6                 # sezónní topný faktor splitu
B_PODIL_PRIMOTOP = 0.15      # část tepla dodají přímotopy v ložnicích (COP 1)
B_UC_BOJLER = 0.98

# --- soustava B2: split + TČ bojler na TUV ----------------------------
# TČ bojler ~42k vs. el. bojler 18k; štítkový COP ~2,7, ale v zimě bere
# teplo ze vzduchu bytu, které musí dodat split -> efektivní roční COP
# ~2,2 (v létě naopak zadarmo chladí a odvlhčuje).
B2_INV = B_INV + 24_000 * BYTU
B2_OBNOVA = [(13, 40_000 * BYTU), (15, 42_000 * BYTU), (26, 40_000 * BYTU)]
B2_FIX = B_FIX
B2_COP_TUV = 2.2


def rocni_palivo_A(cena_plyn=CENA_PLYN):
    return (Q_TOPENI / A_UC_TOPENI + Q_TUV / A_UC_TUV) * cena_plyn


def _el_topeni():
    return Q_TOPENI * ((1 - B_PODIL_PRIMOTOP) / B_SCOP + B_PODIL_PRIMOTOP)


def rocni_palivo_B(cena_el=CENA_EL_NT):
    return (_el_topeni() + Q_TUV / B_UC_BOJLER) * cena_el


def rocni_palivo_B2(cena_el=CENA_EL_NT):
    return (_el_topeni() + Q_TUV / B2_COP_TUV) * cena_el


# --- soustava C: split na topení + plyn jen na TUV --------------------
# Průtokový kondenzační ohřívač ~25k + odkouření ~15k na byt; plynová
# přípojka (stálé platby + revize) zůstává, ale nese jen odběr na TUV.
C_INV = (45_000 + 8_000 + 9_000 + 25_000 + 15_000) * BYTU
C_OBNOVA = [(13, 40_000 * BYTU), (15, 20_000 * BYTU), (26, 40_000 * BYTU)]
C_FIX = B_FIX + (3_000 + 1_500) * BYTU
C_UC_TUV = 0.80


def rocni_palivo_C(cena_el=CENA_EL_NT, cena_plyn=CENA_PLYN):
    return _el_topeni() * cena_el + Q_TUV / C_UC_TUV * cena_plyn


# --- soustava H: hybrid — plná plynová soustava + menší splity ---------
# Odpověď na obavu z hluku/odtávání TČ v mrazech: plyn (kotle+radiátory
# jako A — musí pokrýt návrhovou ztrátu) nese tuhé mrazy (~30 % tepla)
# a TUV, menší ~2,5kW splity zbytek sezóny (v mírných teplotách COP ~4)
# + letní chlazení. Platí se ale obě investice i oboje stálé platby.
H_INV = A_INV + (35_000 + 9_000) * BYTU   # + menší splity a elektro
H_OBNOVA = [(13, 35_000 * BYTU), (17, 45_000 * BYTU), (26, 35_000 * BYTU)]
H_FIX = A_FIX + 800 * BYTU
H_PODIL_PLYN = 0.30
H_COP_SPLIT = 4.0            # split běží jen mimo mrazy


def rocni_palivo_H(cena_el=CENA_EL_NT, cena_plyn=CENA_PLYN):
    return ((Q_TOPENI * H_PODIL_PLYN / A_UC_TOPENI + Q_TUV / A_UC_TUV)
            * cena_plyn
            + Q_TOPENI * (1 - H_PODIL_PLYN) / H_COP_SPLIT * cena_el)


def npv(investice, obnova, fix, palivo_rok):
    """Kumulativní diskontované náklady po letech 0..ROKY."""
    prubeh = [investice]
    for rok in range(1, inp.ROKY + 1):
        d = (1 + inp.DISKONT) ** rok
        e = (1 + inp.ESKALACE_PLYN) ** rok
        rocni = (palivo_rok * e + fix) / d
        rocni += sum(c / d for r, c in obnova if r == rok)
        prubeh.append(prubeh[-1] + rocni)
    return prubeh


def main():
    os.makedirs(VYSTUPY, exist_ok=True)
    print(f"Potřeba tepla po zateplení: topení {Q_TOPENI/1000:.1f} + "
          f"TUV {Q_TUV/1000:.1f} MWh/rok (celý dům)")

    a = npv(A_INV, A_OBNOVA, A_FIX, rocni_palivo_A())
    b = npv(B_INV, B_OBNOVA, B_FIX, rocni_palivo_B())
    b2 = npv(B2_INV, B2_OBNOVA, B2_FIX, rocni_palivo_B2())
    c = npv(C_INV, C_OBNOVA, C_FIX, rocni_palivo_C())
    h = npv(H_INV, H_OBNOVA, H_FIX, rocni_palivo_H())

    print(f"\n{'':30s}{'A: plyn':>12s}{'B: el.bojler':>14s}{'B2: TČ bojler':>15s}{'C: TUV plyn':>13s}{'H: hybrid':>12s}")
    print(f"{'investice (dům) [mil.]':30s}{A_INV/1e6:>12.2f}{B_INV/1e6:>14.2f}{B2_INV/1e6:>15.2f}{C_INV/1e6:>13.2f}{H_INV/1e6:>12.2f}")
    print(f"{'palivo/elektřina [Kč/rok]':30s}{rocni_palivo_A():>12,.0f}{rocni_palivo_B():>14,.0f}{rocni_palivo_B2():>15,.0f}{rocni_palivo_C():>13,.0f}{rocni_palivo_H():>12,.0f}")
    print(f"{'stálé platby+servis [Kč/rok]':30s}{A_FIX:>12,.0f}{B_FIX:>14,.0f}{B2_FIX:>15,.0f}{C_FIX:>13,.0f}{H_FIX:>12,.0f}")
    print(f"{'NPV 30 let [mil. Kč]':30s}{a[-1]/1e6:>12.2f}{b[-1]/1e6:>14.2f}{b2[-1]/1e6:>15.2f}{c[-1]/1e6:>13.2f}{h[-1]/1e6:>12.2f}")
    print(f"\nRozdíl za 30 let: {(a[-1]-b[-1])/1e6:+.2f} mil. Kč ve prospěch "
          f"{'B (split)' if a[-1] > b[-1] else 'A (plyn)'} "
          f"= {(a[-1]-b[-1])/BYTU/1000:+.0f} tis. Kč/byt")

    print("\nCitlivost — NPV(A) − NPV(B) [tis. Kč, kladné = vyhrává split]:")
    ceny_el = [4.0, 4.5, 5.5, 6.5]
    print("  plyn\\el " + "".join(f"{c:>9.1f}" for c in ceny_el))
    for cp in [2.0, 2.6, 3.2, 3.8]:
        radek = f"  {cp:5.1f}   "
        for ce in ceny_el:
            da = npv(A_INV, A_OBNOVA, A_FIX, rocni_palivo_A(cp))[-1]
            db = npv(B_INV, B_OBNOVA, B_FIX, rocni_palivo_B(ce))[-1]
            radek += f"{(da-db)/1000:>9.0f}"
        print(radek)

    fig, ax = plt.subplots(figsize=(9, 5))
    roky = list(range(inp.ROKY + 1))
    ax.plot(roky, [x / 1e6 for x in a], label="A: 5× plynový kotel + radiátory",
            color="tab:orange")
    ax.plot(roky, [x / 1e6 for x in b], label="B: 5× split + el. bojler",
            color="tab:blue")
    ax.plot(roky, [x / 1e6 for x in b2], label="B2: 5× split + TČ bojler",
            color="tab:green")
    ax.plot(roky, [x / 1e6 for x in h], label="H: hybrid plyn + split",
            color="tab:red", linestyle="--")
    ax.set_xlabel("rok")
    ax.set_ylabel("kumulativní diskontované náklady [mil. Kč]")
    ax.set_title(f"Vytápění po zateplení — plyn {CENA_PLYN} vs. "
                 f"elektřina NT {CENA_EL_NT} Kč/kWh (celý dům)")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.tight_layout()
    cesta = os.path.join(VYSTUPY, "vytapeni.png")
    fig.savefig(cesta, dpi=140)
    print(f"\nGraf uložen: {cesta}")


if __name__ == "__main__":
    main()
