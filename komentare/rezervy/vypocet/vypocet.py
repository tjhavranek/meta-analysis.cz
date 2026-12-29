"""Kolik by vynesly rezervy České národní banky, kdyby bylo 70 % ve světových akciích?

Spuštění:   python vypocet.py
Jiný podíl: python vypocet.py --podil 50

Stačí Python 3.8 nebo novější, žádné další balíčky ani internet. Vstupy jsou ve složce
data, jejich popis a zdroje v souboru CTIMNE.txt. Všechny částky jsou v miliardách korun.

Tomáš Havránek, https://meta-analysis.cz/komentare/rezervy/, licence CC BY 4.0
"""
import argparse
import csv
import sys
from math import prod, sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
ROKY = range(2020, 2026)
START = "2019-09-30"

# Předpoklady, které nejsou ve zveřejněných datech (odhady)
SPRAVOVANA_CAST = 0.987      # do roku 2020: jakou část rezerv banka aktivně spravovala
ZBYTEK_4Q2019 = -0.003       # výnos dluhopisů a hotovosti v říjnu až prosinci 2019, v cizích měnách
MENY_2019 = {"EUR": .58, "USD": .24, "CAD": .06, "AUD": .04, "GBP": .03, "JPY": .03, "SEK": .02}
REZERVY_START = 3408.855       # 30. 9. 2019, ČNB
REZERVY_DNES = 3595.2        # aktivně spravované, 30. 9. 2026: 147,104 mld. EUR po 24,44 Kč, ČNB
ZTRATA_2025 = 350.135        # neuhrazená ztráta ČNB na konci roku 2025
INTERVENCE_2022 = 25.5       # prodej eur na obranu koruny v roce 2022, mld. EUR


def nacti(soubor, klic):
    with open(DATA / soubor, encoding="utf-8", newline="") as f:
        return {r[klic]: {k: float(v) if v else None for k, v in r.items() if k != klic}
                for r in csv.DictReader(f)}


CNB = {int(r): v for r, v in nacti("cnb_rocni.csv", "rok").items()}
KURZ = nacti("kurzy_cnb.csv", "datum")
AKCIE = nacti("vynosy_akcii.csv", "obdobi")
PORTFOLIO = {int(r): v for r, v in nacti("druhy_prepocet.csv", "rok").items()}
KONEC = {int(d[:4]): d for d in KURZ if d != START}      # poslední den roku, kdy ČNB vyhlásila kurz


def obdobi():
    """Říjen až prosinec 2019 a pak celé roky: označení, rok, první a poslední den."""
    yield "2019Q4", 2019, START, KONEC[2019]
    for rok in ROKY:
        yield str(rok), rok, KONEC[rok - 1], KONEC[rok]


def v_korunach(vynos_pct, mena, od, do):
    """Výnos v cizí měně převedený do korun kurzem ČNB."""
    return (1 + vynos_pct / 100) * KURZ[do][mena] / KURZ[od][mena] - 1


def index(nazev, o, od, do):
    r = AKCIE[o]
    if nazev in ("acwi", "world"):
        return v_korunach(r[nazev + "_eur_pct"], "EUR", od, do)
    return r[nazev + "_czk_pct"] / 100


# ------------------------------------------------------------------ první (hlavní) výpočet

def spravovane(rok):
    """Rezervy, které banka aktivně spravuje, na konci roku."""
    r = CNB[rok]
    if r["spravovane_konec_mld_eur"]:
        return r["spravovane_konec_mld_eur"] * KURZ[KONEC[rok]]["EUR"]
    return SPRAVOVANA_CAST * r["rezervy_konec_mld_czk"]


def rozklad(rok):
    """Rozdělí zveřejněný výnos rezerv na výnos akcií a výnos zbytku (dluhopisy, hotovost, zlato)."""
    r = CNB[rok]
    akcie = [CNB[x]["podil_akcii_konec_pct"] / 100 * spravovane(x) for x in (rok - 1, rok)]
    podil = sum(akcie) / (spravovane(rok - 1) + spravovane(rok))
    v_menach, v_czk = r["vynos_v_menach_pct"] / 100, r["vynos_v_korunach_pct"] / 100
    vynos_akcii = r["vynos_akcii_mld_czk"] / (sum(akcie) / 2)
    zbytek = (v_menach - podil * vynos_akcii) / (1 - podil)
    kurz = (1 + v_czk) / (1 + v_menach)
    return {"celkem": v_czk, "akcie": (1 + vynos_akcii) * kurz - 1, "zbytek": (1 + zbytek) * kurz - 1,
            "podil": podil}


def prvni_vypocet(podil=0.70, nazev="acwi", kosik_cnb=False, od_roku=2019, kroky=1, reinvestice=True,
                  naskok=None):
    """O kolik víc by banka měla. Rozdíl z minulých let se znovu investuje. S argumentem naskok
    vynášejí akcie (i ty, které banka opravdu měla) jen o tolik procentních bodů ročně víc než zbytek."""
    navic, vystup = 0.0, []
    for n, (o, rok, od, do) in enumerate(x for x in obdobi() if x[1] >= od_roku):
        akcie = index(nazev, o, od, do)
        if rok == 2019:
            zaklad = SPRAVOVANA_CAST * REZERVY_START
            kurz = sum(v * (KURZ[do][m] / KURZ[od][m] - 1) for m, v in MENY_2019.items())
            zbytek = (1 + ZBYTEK_4Q2019) * (1 + kurz) - 1
            dnes = CNB[2019]["podil_akcii_konec_pct"] / 100
            skutecny = dnes * akcie + (1 - dnes) * zbytek
        else:
            zaklad, r = spravovane(rok - 1), rozklad(rok)
            zbytek, skutecny, dnes = r["zbytek"], r["celkem"], r["podil"]
            if kosik_cnb:
                akcie = r["akcie"]
        if naskok is not None:
            akcie = zbytek + naskok / 100 * (0.25 if rok == 2019 else 1)
            skutecny = dnes * akcie + (1 - dnes) * zbytek
        cil = min(podil, max(dnes, podil * (n + 1) / kroky))
        celkem = zaklad + (navic if reinvestice else 0)
        rozdil = celkem * (cil * akcie + (1 - cil) * zbytek) - zaklad * skutecny
        navic += rozdil
        # čistý příliv nebo odliv rezerv (intervence, eura z EU...), stejný jako ve skutečnosti
        tok = spravovane(rok) - zaklad * (1 + skutecny)
        mimo = ((1 - cil) * celkem * (1 + zbytek) + tok) / KURZ[do]["EUR"]
        vystup.append({"rok": rok, "akcie": akcie, "skutecny": skutecny, "rozdil": rozdil,
                       "navic": navic, "mimo_akcie_eur": mimo})
    return vystup


def norsky_fond():
    """Celé rezervy od roku 2020 s výnosem norského státního fondu."""
    navic = 0.0
    for o, rok, od, do in obdobi():
        if rok > 2019:
            vynos = v_korunach(AKCIE[o]["norsky_fond_nok_pct"], "NOK", od, do)
            navic += (spravovane(rok - 1) + navic) * vynos - spravovane(rok - 1) * rozklad(rok)["celkem"]
    return navic


# ------------------------------------------------------------------ druhý přepočet

def druhy_prepocet(podil=0.70, postupne=False):
    """Jiný postup: vychází ze zveřejněných stavů akcií a dluhopisů, akcie lze kupovat jen
    za dluhopisy, které banka opravdu měla, a základem jsou celé devizové rezervy."""
    def stav(rok, sl):
        return PORTFOLIO[rok][sl]

    # stav k 30. 9. 2019 není zveřejněný: tři čtvrtiny cesty mezi konci let 2018 a 2019
    zari = {k: 0.25 * v + 0.75 * PORTFOLIO[2019][k] for k, v in PORTFOLIO[2018].items() if v is not None}

    def mistni_vynos(pocatek, rok, co):
        pct = stav(rok, co + "_vynos_v_menach_pct")
        if pct is not None:
            return pct / 100
        prumer = (pocatek[co + "_konec_mld_czk"] + stav(rok, co + "_konec_mld_czk")) / 2
        return stav(rok, co + "_vynos_bez_kurzu_mld_czk") / prumer

    def kurzovy_vynos(pocatek, co, od, do):
        vahy = {m: pocatek[f"{co}_{m}_pct"] for m in ("EUR", "USD", "CAD", "AUD", "GBP", "JPY", "SEK", "CNY")}
        return sum(v * (KURZ[do][m] / KURZ[od][m] - 1) for m, v in vahy.items()) / sum(vahy.values())

    navic, vystup, pocatecni_podil = 0.0, [], None
    for o, rok, od, do in obdobi():
        p = zari if rok == 2019 else PORTFOLIO[rok - 1]
        rezervy = REZERVY_START if rok == 2019 else CNB[rok - 1]["rezervy_konec_mld_czk"]
        a, d = p["akcie_konec_mld_czk"], p["dluhopisy_konec_mld_czk"]
        if rok == 2019:
            mistni = (1 + mistni_vynos(PORTFOLIO[2018], 2019, "dluhopisy")) ** 0.25 - 1
            va = AKCIE["2019Q4"]["akcie_cnb_czk_pct"] / 100
            pocatecni_podil = a / rezervy
        else:
            mistni = mistni_vynos(p, rok, "dluhopisy")
            va = (1 + mistni_vynos(p, rok, "akcie")) * (1 + kurzovy_vynos(p, "akcie", od, do)) - 1
        vd = (1 + mistni) * (1 + kurzovy_vynos(p, "dluhopisy", od, do)) - 1
        # nákupy akcií, které banka během roku opravdu udělala (počítáno v polovině období)
        nakup = (stav(rok, "akcie_konec_mld_czk") - a * (1 + va)) / sqrt(1 + va)
        skutecnost = a * va + d * vd + nakup * (sqrt(1 + va) - sqrt(1 + vd))
        cil = podil
        if postupne:                                    # 36 měsíců, nákupy vždy v lednu
            mesicu = 0 if rok == 2019 else 3 + 12 * (rok - 2020)
            cil = pocatecni_podil + min(mesicu / 36, 1) * (podil - pocatecni_podil)
        k_dispozici = a + d + navic
        v_akciich = min(cil * (rezervy + navic), k_dispozici)
        svet = v_korunach(AKCIE[o]["acwi_usd_pct"], "USD", od, do)
        rozdil = v_akciich * svet + (k_dispozici - v_akciich) * vd - skutecnost
        if postupne and rok == 2019:
            rozdil = 0.0                                # nákupy začínají až v lednu 2020
        vystup.append({"rok": rok, "rozdil": rozdil, "navic": navic + rozdil,
                       "podil": v_akciich / (rezervy + navic),
                       "mimo_akcie_eur": (rezervy + navic - v_akciich) / KURZ[od]["EUR"]})
        navic += rozdil
    return vystup


# ------------------------------------------------------------------ výstup

def stavy_uctu():
    """Neuhrazená ztráta ČNB na konci let, zpětně od konce roku 2025 podle ročních výsledků."""
    stav, vystup = -ZTRATA_2025, {}
    for rok in range(2025, 2018, -1):
        vystup[rok] = stav
        stav -= CNB[rok]["vysledek_cnb_mld_czk"]
    return vystup


def varianty(podil=0.70):
    konec = lambda **k: prvni_vypocet(podil, **k)[-1]["navic"]
    return [
        ("Hlavní výpočet: světový index MSCI ACWI", konec()),
        ("Druhý přepočet jiným postupem", druhy_prepocet(podil)[-1]["navic"]),
        ("Index MSCI World (jen vyspělé země)", konec(nazev="world")),
        ("Fond kopírující MSCI ACWI, tržní ceny", konec(nazev="etf_acwi")),
        ("Fond kopírující MSCI World, tržní ceny", konec(nazev="etf_world")),
        ("Skladba akcií jako ČNB", konec(kosik_cnb=True)),
        ("Start až 1. ledna 2020", konec(od_roku=2020)),
        ("Postupný nákup ve třech krocích, 2019 až 2021", konec(kroky=3)),
        ("Druhý přepočet, postupný nákup do ledna 2023", druhy_prepocet(podil, postupne=True)[-1]["navic"]),
        ("Zisky navíc se dál neinvestují", konec(reinvestice=False)),
    ]


def rocne(vystup, sloupec):
    """Průměrný výnos za rok od října 2019 do konce roku 2025."""
    return prod(1 + x[sloupec] for x in vystup) ** (1 / 6.25) - 1


def rok_jako_2008():
    return v_korunach(AKCIE["2008"]["acwi_eur_pct"], "EUR", KONEC[2007], KONEC[2008])


def cislo(x, mist=0, znamenko=False):
    s = f"{x:{'+' if znamenko else ''},.{mist}f}".replace(",", " ").replace(".", ",")
    return s.replace("-", "−")


def main():
    a = argparse.ArgumentParser(description="Rezervy ČNB s vyšším podílem akcií od října 2019")
    a.add_argument("--podil", type=float, default=70, help="podíl akcií v procentech (výchozí 70)")
    pct = a.parse_args().podil
    if not 0 < pct <= 100:
        a.error("podíl musí být mezi 0 a 100")
    podil = pct / 100
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    hlavni, druhy, ucet = prvni_vypocet(podil), druhy_prepocet(podil), stavy_uctu()
    navic = hlavni[-1]["navic"]
    print(f"REZERVY ČNB S {cislo(pct)} % VE SVĚTOVÝCH AKCIÍCH OD 1. 10. 2019 (mld. Kč)\n")
    print(f"Navíc na konci roku 2025:            {cislo(navic)}")
    print(f"Průměr za rok (6,25 roku):           {cislo(navic / 6.25)}")
    print(f"Po započtení staré ztráty {cislo(ZTRATA_2025)}:       {cislo(navic - ZTRATA_2025)}")
    print(f"Světové akcie v Kč, ročně:           {cislo(100 * rocne(hlavni, 'akcie'), 1)} %")
    print(f"Celé rezervy ČNB v Kč, ročně:        {cislo(100 * rocne(hlavni, 'skutecny'), 1)} %\n")

    print("ROK PO ROCE  | výsledek ČNB za rok (změna)  | součet se staršími ztrátami (stav)")
    print("             | skutečnost s akciemi  rozdíl | skutečnost s akciemi  rozdíl")
    for x in hlavni:
        r, v = x["rok"], CNB[x["rok"]]["vysledek_cnb_mld_czk"]
        print(f"{r}{'*' if r == 2019 else '':9}|"
              f"{cislo(v):>11} {cislo(v + x['rozdil']):>9} {cislo(x['rozdil'], 0, True):>8} |"
              f"{cislo(ucet[r]):>11} {cislo(ucet[r] + x['navic']):>9} {cislo(x['navic'], 0, True):>8}")
    print("* výsledek banky za celý rok 2019, akcie až od října")

    print("\nVARIANTY: navíc na konci roku 2025")
    for nazev, castka in varianty(podil):
        print(f"  {nazev:50}{cislo(castka):>6}")
    print(f"  {'Celé rezervy s výnosem norského fondu od r. 2020':50}{cislo(norsky_fond()):>6}")

    maly, velky = (prvni_vypocet(podil, naskok=x)[-1]["navic"] for x in (3, 4))
    print(f"  {'Kdyby akcie (i skutečné) vynesly jen o 3 až 4 body víc':50}{cislo(maly):>6} až {cislo(velky)}")

    print("\nJINÝ PODÍL AKCIÍ: navíc na konci roku 2025 (hlavní výpočet)")
    for p in (30, 50, 60, 70):
        print(f"  {p} % {cislo(prvni_vypocet(p / 100)[-1]['navic']):>6}")

    i22 = [x["rok"] for x in hlavni].index(2022)
    v22 = CNB[2022]["vysledek_cnb_mld_czk"]
    print("\nŠPATNÉ ROKY")
    print(f"  Výsledek roku 2022: skutečnost {cislo(v22)}, s akciemi {cislo(v22 + hlavni[i22]['rozdil'])}"
          f" (druhý přepočet {cislo(v22 + druhy[i22]['rozdil'])})")
    print(f"  Mimo akcie na konci roku 2021: {cislo(hlavni[i22 - 1]['mimo_akcie_eur'], 1)} mld. EUR,"
          f" na obranu koruny se v roce 2022 prodalo {cislo(INTERVENCE_2022, 1)}")
    r08 = rok_jako_2008()
    print(f"  Světové akcie v roce 2008: {cislo(100 * r08, 1)} % v Kč; {cislo(pct)} % dnešních rezerv"
          f" ({cislo(REZERVY_DNES)}) by ztratilo {cislo(-podil * REZERVY_DNES * r08)}")
    print("\nVÝHLED: průměrný přínos za rok, kdyby se podíl akcií zvedl z 29,8 % na 70 %")
    print(f"  akcie vynášejí o 3 až 4 procentní body víc než zbytek: "
          f"{cislo(REZERVY_DNES * .402 * .03)} až {cislo(REZERVY_DNES * .402 * .04)}")


if __name__ == "__main__":
    main()
