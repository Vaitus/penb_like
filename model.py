# -*- coding: utf-8 -*-
"""
Fyzika: U-hodnoty vrstvených konstrukcí, redukční činitel nevytápěného
podkroví a měsíční bilanční výpočet potřeby tepla na vytápění podle
ČSN EN ISO 13790 (stejný princip jako zjednodušené hodnocení v PENB,
bez TUV a pomocných energií).
"""
import inputs as inp


def u_stena(tloustka_zdiva, d_izolace_cm, lam_izolace=inp.LAMBDA_EPS_SEDY):
    """U [W/m²K] cihelné stěny s vnějším kontaktním zateplením."""
    r = inp.RSI + inp.RSE + tloustka_zdiva / inp.LAMBDA_CIHLA
    r += (d_izolace_cm / 100.0) / lam_izolace
    return 1.0 / r


def u_pridana(u_puvodni, d_izolace_cm, lam_izolace):
    """U konstrukce po přidání izolace na původní konstrukci s U_puvodni."""
    r = 1.0 / u_puvodni + (d_izolace_cm / 100.0) / lam_izolace
    return 1.0 / r


def b_podkrovi(d_pur_cm):
    """Činitel teplotní redukce b nevytápěného podkroví podle ISO 13789:
    b = H_ue / (H_iu + H_ue). Zateplení šikminy PUR pěnou podkroví
    'přitáhne' k interiéru (b klesá), zapěnění zároveň sníží infiltraci."""
    u_sikmina = u_pridana(inp.U_SIKMINA_PUV, d_pur_cm, inp.LAMBDA_PUR)
    n_podkrovi = inp.N_PODKROVI_PO if d_pur_cm > 0 else inp.N_PODKROVI_PRED
    h_ue = u_sikmina * inp.A_PODKROVI_STRECHA + 0.34 * n_podkrovi * inp.V_PODKROVI
    h_iu = (inp.U_STENA_BYT_PODKROVI * inp.A_STENA_BYT_PODKROVI
            + inp.U_STROP_POD_PODKROVIM * inp.A_PODKROVI_PODLAHA)
    return h_ue / (h_iu + h_ue)


def merna_ztrata(d_fasada_cm, d_strecha_cm, d_pur_cm,
                 nova_okna=True, lam_fasada=inp.LAMBDA_EPS_SEDY):
    """Měrná tepelná ztráta H = H_tr + H_ve [W/K] celé vytápěné zóny."""
    h_tr = 0.0
    for _, tl, plocha in inp.USEKY_STEN:
        h_tr += u_stena(tl, d_fasada_cm, lam_fasada) * plocha
    u_okno = inp.U_OKNA_NOVA if nova_okna else inp.U_OKNA_STARA
    h_tr += u_okno * sum(a for _, a in inp.OKNA)
    h_tr += (u_pridana(inp.U_PLOCHA_STRECHA_PUV, d_strecha_cm,
                       inp.LAMBDA_EPS_STRECHA) * inp.A_PLOCHA_STRECHA)
    b = b_podkrovi(d_pur_cm)
    h_tr += b * (inp.U_STENA_BYT_PODKROVI * inp.A_STENA_BYT_PODKROVI
                 + inp.U_STROP_POD_PODKROVIM * inp.A_PODKROVI_PODLAHA)
    h_tr += inp.B_PODLAHA_DOLE * inp.U_PODLAHA_DOLE * inp.A_PODLAHA_DOLE
    h_ve = 0.34 * inp.N_VETRANI * inp.V_VZDUCH
    return h_tr + h_ve


def potreba_tepla(d_fasada_cm, d_strecha_cm, d_pur_cm,
                  nova_okna=True, lam_fasada=inp.LAMBDA_EPS_SEDY):
    """Roční potřeba tepla na vytápění Q_nd [kWh/rok], měsíční metoda
    ISO 13790 s faktorem využitelnosti zisků."""
    h = merna_ztrata(d_fasada_cm, d_strecha_cm, d_pur_cm,
                     nova_okna, lam_fasada)
    g = inp.G_NOVA if nova_okna else inp.G_STARA
    g_eff = g * inp.PODIL_ZASKLENI * inp.F_STINENI
    tau = inp.C_M * inp.A_PODLAHOVA / 3600.0 / h     # časová konstanta [h]
    a = 1.0 + tau / 15.0
    q_rok = 0.0
    for m in range(12):
        hodin = 24.0 * inp.DNY[m]
        q_ht = h * (inp.T_INT - inp.TE_MES[m]) * hodin / 1000.0
        if q_ht <= 0:
            continue
        q_int = inp.Q_INT * inp.A_PODLAHOVA * hodin / 1000.0
        q_sol = sum(a_ok * g_eff * inp.SOL_MES[ori][m] for ori, a_ok in inp.OKNA)
        gamma = (q_int + q_sol) / q_ht
        if abs(gamma - 1.0) < 1e-9:
            eta = a / (a + 1.0)
        else:
            eta = (1.0 - gamma ** a) / (1.0 - gamma ** (a + 1.0))
        q_rok += max(0.0, q_ht - eta * (q_int + q_sol))
    return q_rok


def navrhovy_vykon(d_fasada_cm, d_strecha_cm, d_pur_cm, nova_okna=True):
    """Návrhová tepelná ztráta [kW] při te = T_E_NAVRH (pro dimenzování kotlů)."""
    h = merna_ztrata(d_fasada_cm, d_strecha_cm, d_pur_cm, nova_okna)
    return h * (inp.T_INT - inp.T_E_NAVRH) / 1000.0
