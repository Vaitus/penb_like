# -*- coding: utf-8 -*-
"""
Ekonomická optimalizace tloušťek izolací: celkové náklady za hodnocené
období = investice + diskontované náklady na plyn. Hledá minimum na
mřížce tlouštěk (fasáda × plochá střecha × šikmina PUR).

Spuštění:  python3 optimize.py
Výstup:    tabulky do konzole + grafy do ./vystupy/
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import inputs as inp
import model

VYSTUPY = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vystupy")

# plochy pro investici (zatepluje se hrubá fasáda vč. ostění ~ +5 %)
A_FASADA = 1.05 * sum(p for _, _, p in inp.USEKY_STEN)
A_STRECHA = inp.A_PLOCHA_STRECHA * 1.05
A_PUR = inp.A_PODKROVI_STRECHA


def pv_faktor():
    """Současná hodnota 1 Kč ročních nákladů po dobu ROKY let."""
    q = (1 + inp.ESKALACE_PLYN) / (1 + inp.DISKONT)
    return q * (1 - q ** inp.ROKY) / (1 - q)


def investice(d_fas, d_str, d_pur, cena_etics=inp.CENA_ETICS_EPS):
    celkem = 0.0
    if d_fas > 0:
        celkem += A_FASADA * (cena_etics[0] + cena_etics[1] * d_fas)
    if d_str > 0:
        celkem += A_STRECHA * (inp.CENA_STRECHA[0] + inp.CENA_STRECHA[1] * d_str)
    if d_pur > 0:
        celkem += A_PUR * (inp.CENA_PUR[0] + inp.CENA_PUR[1] * d_pur)
    return celkem


def naklady_plyn_rok(q_nd):
    return q_nd / inp.UCINNOST_SOUSTAVY * inp.CENA_PLYN


def celkove_naklady(d_fas, d_str, d_pur, cena_etics=inp.CENA_ETICS_EPS,
                    lam_fasada=inp.LAMBDA_EPS_SEDY):
    q_nd = model.potreba_tepla(d_fas, d_str, d_pur, lam_fasada=lam_fasada)
    return (investice(d_fas, d_str, d_pur, cena_etics)
            + pv_faktor() * naklady_plyn_rok(q_nd)), q_nd


def najdi_optimum(cena_etics=inp.CENA_ETICS_EPS, lam_fasada=inp.LAMBDA_EPS_SEDY):
    tloustky = range(0, 32, 2)
    nejlepsi = None
    for d_fas in tloustky:
        for d_str in tloustky:
            for d_pur in tloustky:
                naklady, q_nd = celkove_naklady(d_fas, d_str, d_pur,
                                                cena_etics, lam_fasada)
                if nejlepsi is None or naklady < nejlepsi[0]:
                    nejlepsi = (naklady, d_fas, d_str, d_pur, q_nd)
    return nejlepsi


def tabulka_u_hodnot(d_fas, d_str, d_pur):
    print("\n--- U-hodnoty před / po (W/m²K), požadavek ČSN 73 0540-2 ---")
    radky = []
    for nazev, tl, _ in inp.USEKY_STEN:
        radky.append((nazev, model.u_stena(tl, 0),
                      model.u_stena(tl, d_fas), 0.30, 0.25))
    radky.append(("plochá střecha", inp.U_PLOCHA_STRECHA_PUV,
                  model.u_pridana(inp.U_PLOCHA_STRECHA_PUV, d_str,
                                  inp.LAMBDA_EPS_STRECHA), 0.24, 0.16))
    radky.append(("šikmina podkroví", inp.U_SIKMINA_PUV,
                  model.u_pridana(inp.U_SIKMINA_PUV, d_pur, inp.LAMBDA_PUR),
                  0.24, 0.16))
    radky.append(("okna", inp.U_OKNA_STARA, inp.U_OKNA_NOVA, 1.50, 1.20))
    for nazev, pred, po, u_n, u_rec in radky:
        ok = "OK" if po <= u_n else "NEVYHOVÍ"
        rec = " (splní i doporučenou)" if po <= u_rec else ""
        print(f"  {nazev:30s} {pred:5.2f} -> {po:5.2f}   U_N={u_n:.2f} {ok}{rec}")


def graf_citlivosti(d_str_opt, d_pur_opt):
    tloustky = list(range(0, 31))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))

    for cena_plyn, barva in [(2.0, "tab:green"), (2.6, "tab:blue"),
                             (3.5, "tab:red")]:
        puvodni = inp.CENA_PLYN
        inp.CENA_PLYN = cena_plyn
        naklady = [celkove_naklady(d, d_str_opt, d_pur_opt)[0] / 1e6
                   for d in tloustky]
        inp.CENA_PLYN = puvodni
        d_min = tloustky[naklady.index(min(naklady))]
        ax1.plot(tloustky, naklady, color=barva,
                 label=f"plyn {cena_plyn:.1f} Kč/kWh (opt. {d_min} cm)")
        ax1.plot(d_min, min(naklady), "o", color=barva)
    ax1.set_xlabel("tloušťka šedého EPS na fasádě [cm]")
    ax1.set_ylabel(f"investice + plyn za {inp.ROKY} let [mil. Kč]")
    ax1.set_title("Celkové náklady vs. tloušťka zateplení fasády")
    ax1.legend()
    ax1.grid(alpha=0.3)

    q = [model.potreba_tepla(d, d_str_opt, d_pur_opt) / inp.A_PODLAHOVA
         for d in tloustky]
    ax2.plot(tloustky, q, color="tab:blue")
    ax2.set_xlabel("tloušťka šedého EPS na fasádě [cm]")
    ax2.set_ylabel("měrná potřeba tepla [kWh/m²·rok]")
    ax2.set_title("Potřeba tepla na vytápění (po výměně oken)")
    ax2.grid(alpha=0.3)

    fig.tight_layout()
    cesta = os.path.join(VYSTUPY, "optimum_fasada.png")
    fig.savefig(cesta, dpi=140)
    print(f"\nGraf uložen: {cesta}")


def graf_scenare():
    scenare = [
        ("stávající stav\n(stará okna)", model.potreba_tepla(0, 0, 0, nova_okna=False)),
        ("jen trojskla", model.potreba_tepla(0, 0, 0)),
        ("trojskla\n+ fasáda 18 cm", model.potreba_tepla(18, 0, 0)),
        ("+ střecha 24 cm", model.potreba_tepla(18, 24, 0)),
        ("+ šikmina PUR 20 cm\n(kompletní)", model.potreba_tepla(18, 24, 20)),
    ]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    nazvy = [s[0] for s in scenare]
    hodnoty = [s[1] / 1000 for s in scenare]
    bars = ax.bar(nazvy, hodnoty, color=["#b22222", "#e07b39", "#e0c539",
                                         "#7bb348", "#2e8b57"])
    for bar, (_, q) in zip(bars, scenare):
        rocni = naklady_plyn_rok(q)
        ax.annotate(f"{q/1000:.0f} MWh\n{rocni/1000:.0f} tis. Kč/rok",
                    (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    ha="center", va="bottom", fontsize=9)
    ax.set_ylabel("potřeba tepla na vytápění [MWh/rok]")
    ax.set_title("Postupné kroky rekonstrukce — celý dům (285 m²)")
    ax.set_ylim(0, max(hodnoty) * 1.25)
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    cesta = os.path.join(VYSTUPY, "scenare.png")
    fig.savefig(cesta, dpi=140)
    print(f"Graf uložen: {cesta}")


def main():
    os.makedirs(VYSTUPY, exist_ok=True)
    print(f"Vytápěná plocha: {inp.A_PODLAHOVA:.0f} m², "
          f"plocha fasád k zateplení: {A_FASADA:.0f} m²")
    print(f"PV faktor ({inp.ROKY} let, diskont {inp.DISKONT:.0%}, "
          f"eskalace {inp.ESKALACE_PLYN:.0%}): {pv_faktor():.1f}")

    q0_stare = model.potreba_tepla(0, 0, 0, nova_okna=False)
    q0 = model.potreba_tepla(0, 0, 0)
    print(f"\nPotřeba tepla nyní (stará okna): {q0_stare/1000:.1f} MWh/rok "
          f"({q0_stare/inp.A_PODLAHOVA:.0f} kWh/m²·rok), "
          f"plyn ~{naklady_plyn_rok(q0_stare)/1000:.0f} tis. Kč/rok")
    print(f"Po výměně oken za trojskla:      {q0/1000:.1f} MWh/rok")

    print("\n=== Optimum — šedý EPS na fasádě ===")
    naklady, d_fas, d_str, d_pur, q_nd = najdi_optimum()
    inv = investice(d_fas, d_str, d_pur)
    print(f"fasáda EPS {d_fas} cm | plochá střecha {d_str} cm | šikmina PUR {d_pur} cm")
    print(f"potřeba tepla: {q_nd/1000:.1f} MWh/rok "
          f"({q_nd/inp.A_PODLAHOVA:.0f} kWh/m²·rok)")
    print(f"investice: {inv/1e6:.2f} mil. Kč, plyn: "
          f"{naklady_plyn_rok(q_nd)/1000:.0f} tis. Kč/rok")
    uspora = naklady_plyn_rok(q0) - naklady_plyn_rok(q_nd)
    print(f"úspora proti nezateplenému (s trojskly): {uspora/1000:.0f} tis. Kč/rok, "
          f"prostá návratnost {inv/uspora:.0f} let")

    print("\n=== Varianta — minerální vata na fasádě ===")
    n_mw, f_mw, s_mw, p_mw, q_mw = najdi_optimum(inp.CENA_ETICS_MW, inp.LAMBDA_MW)
    print(f"fasáda MW {f_mw} cm | střecha {s_mw} cm | PUR {p_mw} cm | "
          f"{q_mw/1000:.1f} MWh/rok | náklady za {inp.ROKY} let "
          f"o {(n_mw-naklady)/1000:.0f} tis. Kč vyšší než EPS")

    # plochá část optima — co je do 1 % od minima
    okoli = []
    for d in range(0, 31, 2):
        c, _ = celkove_naklady(d, d_str, d_pur)
        if c <= naklady * 1.01:
            okoli.append(d)
    print(f"\nTloušťky fasády do 1 % od optima: {okoli} cm (křivka je plochá)")

    tabulka_u_hodnot(d_fas, d_str, d_pur)

    vykon_pred = model.navrhovy_vykon(0, 0, 0, nova_okna=False)
    vykon_po = model.navrhovy_vykon(d_fas, d_str, d_pur)
    print(f"\nNávrhová tepelná ztráta domu (-12 °C): "
          f"{vykon_pred:.0f} kW před -> {vykon_po:.0f} kW po zateplení")
    print(f"  tj. ~{vykon_po/5:.1f} kW na byt — kotle dimenzovat podle TUV, ne vytápění")

    graf_citlivosti(d_str, d_pur)
    graf_scenare()


if __name__ == "__main__":
    main()
