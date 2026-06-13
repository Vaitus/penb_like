# -*- coding: utf-8 -*-
"""
Vstupy modelu — geometrie domu, konstrukce, klima, ceny.
Všechno, co se dá změnit, je tady. Hodnoty označené (ODHAD) jsou moje
předpoklady tam, kde nebyl přesný údaj — po doměření stačí přepsat.

Dům: řadový bytový dům, 5 podlaží po 1 bytě (~60 m²), šířka průčelí 8 m,
konstrukční výška podlaží 3,2 m. Nejvyšší byt jen 45 m² pod plochou
střechou, vedle něj nevytápěná podkrovní místnost pod šikmou střechou
(taškami), plán zateplit stříkanou izolací. Boční stěny sousedí.
Nejnižší byt částečně zapuštěný ("jakoby sklep").
"""

# ----------------------------------------------------------------------
# Geometrie
# ----------------------------------------------------------------------
SIRKA_PRUCELI = 8.0      # m
VYSKA_PODLAZI = 3.2      # m, konstrukční
SVETLA_VYSKA = 2.9       # m (ODHAD)
PLOCHA_BYTU = [60, 60, 60, 60, 45]   # m², odspodu nahoru
A_PODLAHOVA = sum(PLOCHA_BYTU)       # 285 m² vytápěná podlahová plocha
V_VZDUCH = A_PODLAHOVA * SVETLA_VYSKA  # m³ vnitřního vzduchu

# Okna na patro (m²) — z rozměrů od uživatele:
# předek: pokoj 1,8×1,5 + chodba 1,4×2,0; zadek: balkonové dveře+okénko
# (ODHAD 0,9×2,2 + 1,0×1,2) + pokoj 1,6×1,5
OKNA_PREDEK_PATRO = 1.8 * 1.5 + 1.4 * 2.0          # 5.50 m²
OKNA_ZADEK_PATRO = 0.9 * 2.2 + 1.0 * 1.2 + 1.6 * 1.5  # 5.58 m²
# orientace fasád (ODHAD — neznámá; V/Z je neutrální střed):
ORIENTACE_PREDEK = "E"
ORIENTACE_ZADEK = "W"

# ----------------------------------------------------------------------
# Konstrukce — stávající stav
# ----------------------------------------------------------------------
LAMBDA_CIHLA = 0.80   # W/mK, plná cihla starší zdivo (ČSN 73 0540-3)
RSI, RSE = 0.13, 0.04

# Úseky obvodových stěn: (název, tloušťka zdiva [m], plocha čistá [m²])
# Předek: přízemí pokoj 60 cm (š. ~5 m) + chodba 45 cm (š. ~3 m),
# patra 2–4 pokoj 45 / chodba 38; 5. NP předku zabírá podkroví (buffer).
# Zadek: přízemí 60, patra 2–5 45 cm. Plochy = hrubá stěna − okna.
def _net(sirka, vyska, okna):
    return sirka * vyska - okna

USEKY_STEN = [
    # předek (4 vytápěná podlaží u fasády, 5. je podkroví)
    ("predek P0 pokoj 60cm",  0.60, _net(5.0, VYSKA_PODLAZI, 2.7)),
    ("predek P0 chodba 45cm", 0.45, _net(3.0, VYSKA_PODLAZI, 2.8)),
    ("predek P1-3 pokoj 45cm",  0.45, 3 * _net(5.0, VYSKA_PODLAZI, 2.7)),
    ("predek P1-3 chodba 38cm", 0.38, 3 * _net(3.0, VYSKA_PODLAZI, 2.8)),
    # zadek (5 vytápěných podlaží)
    ("zadek P0 60cm",   0.60, _net(8.0, VYSKA_PODLAZI, OKNA_ZADEK_PATRO)),
    ("zadek P1-4 45cm", 0.45, 4 * _net(8.0, VYSKA_PODLAZI, OKNA_ZADEK_PATRO)),
]

OKNA = [  # (orientace, plocha celkem [m²])
    (ORIENTACE_PREDEK, 4 * OKNA_PREDEK_PATRO),   # 4 patra předek
    (ORIENTACE_ZADEK, 5 * OKNA_ZADEK_PATRO),     # 5 pater zadek
]
U_OKNA_STARA, G_STARA = 2.8, 0.75   # stávající (ODHAD)
U_OKNA_NOVA, G_NOVA = 0.80, 0.50    # plánovaná trojskla
PODIL_ZASKLENI = 0.72
F_STINENI = 0.85

# Plochá střecha nad horním bytem
A_PLOCHA_STRECHA = 45.0
U_PLOCHA_STRECHA_PUV = 1.0   # W/m²K (ODHAD, trámový strop + krytina)

# Nevytápěné podkroví vedle horního bytu (buffer)
A_PODKROVI_PODLAHA = 15.0    # m² (ODHAD: 60−45)
A_PODKROVI_STRECHA = 22.0    # m² šikmina s taškami (ODHAD)
V_PODKROVI = 38.0            # m³
U_STENA_BYT_PODKROVI = 1.55  # 38 cm cihla (ODHAD)
A_STENA_BYT_PODKROVI = 13.0  # m²
U_STROP_POD_PODKROVIM = 0.8  # strop 4.NP pod podkrovní místností
U_SIKMINA_PUV = 3.0          # jen tašky a laťování
N_PODKROVI_PRED = 2.0        # h⁻¹, netěsné
N_PODKROVI_PO = 0.3          # h⁻¹, po zapěnění PUR

# Podlaha nejnižšího bytu (na zemině / nad nevytápěným prostorem)
A_PODLAHA_DOLE = 60.0
U_PODLAHA_DOLE = 0.9         # (ODHAD)
B_PODLAHA_DOLE = 0.45        # činitel teplotní redukce k zemině

# ----------------------------------------------------------------------
# Izolanty
# ----------------------------------------------------------------------
LAMBDA_EPS_SEDY = 0.032   # fasáda, šedý EPS (Greywall)
LAMBDA_MW = 0.036         # minerální vata (varianta)
LAMBDA_EPS_STRECHA = 0.037  # EPS 100/150 na plochou střechu
LAMBDA_PUR = 0.038       # stříkaná pěna otevřená buňka (měkká) (ODHAD)

# ----------------------------------------------------------------------
# Provoz a klima
# ----------------------------------------------------------------------
T_INT = 20.0       # °C návrhová vnitřní
T_E_NAVRH = -12.0  # °C návrhová venkovní (nížina)
N_VETRANI = 0.45   # h⁻¹ průměrná intenzita větrání
Q_INT = 4.0        # W/m² vnitřní zisky (lidé+spotřebiče, bytový provoz)
C_M = 165_000.0    # J/m²K — středně těžká stavba (ISO 13790)

# Referenční klima ~Praha (TNI 73 0331 přibližně): měsíční průměry te [°C]
# a globální sluneční ozáření svislých ploch [kWh/m²·měs]
DNY = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
TE_MES = [-1.4, -0.1, 3.6, 8.7, 13.7, 16.8, 18.4, 18.0, 13.8, 8.8, 3.7, -0.2]
SOL_MES = {
    "S": [38, 52, 78, 82, 88, 84, 88, 90, 81, 62, 35, 27],
    "E": [17, 27, 51, 70, 90, 92, 94, 84, 60, 36, 16, 11],
    "W": [17, 27, 51, 70, 90, 92, 94, 84, 60, 36, 16, 11],
    "N": [9, 15, 27, 39, 54, 58, 57, 46, 31, 19, 9, 6],
}

# ----------------------------------------------------------------------
# Ekonomika (ceny vč. DPH, úroveň 2026 — viz REPORT.md, zdroje)
# ----------------------------------------------------------------------
CENA_PLYN = 2.60        # Kč/kWh spalného tepla (citlivost 2,0–3,5)
UCINNOST_SOUSTAVY = 0.88  # kondenzační kotel × rozvody × regulace
ROKY = 30               # hodnocené období
DISKONT = 0.03          # reálná diskontní sazba
ESKALACE_PLYN = 0.01    # reálný roční růst ceny plynu

# Cena opatření = fix [Kč/m²] + slope [Kč/m² za cm tloušťky]
CENA_ETICS_EPS = (1400.0, 25.0)   # komplet zateplovací systém, šedý EPS
CENA_ETICS_MW = (1650.0, 38.0)    # varianta minerální vata
CENA_STRECHA = (900.0, 30.0)      # plochá střecha: nová hydroizolace+práce fix, EPS za cm
CENA_PUR = (60.0, 27.0)           # stříkaná izolace šikminy
