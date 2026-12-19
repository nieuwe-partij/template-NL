#!/usr/bin/env python3
"""Bouwt data/gemeenten-kieskringen.js opnieuw op.

- Gemeenten en kieskringen: de open data van de Kiesraad bij de Tweede
  Kamerverkiezing van 2025 (CC0). Daarin staat per gemeente de kieskring.
- Kaart: gegeneraliseerde gemeentegrenzen van CBS/PDOK (CC BY 4.0), via
  cartomap/nl. De gemeenten worden per kieskring samengevoegd: grenslijnen die
  twee gemeenten van dezelfde kieskring delen vallen weg.

Gebruik:  python3 scripts/build_data.py [jaar]     (jaar van de gemeentegrenzen, standaard 2026)
Alleen de standaardbibliotheek van Python is nodig.
"""
import csv
import io
import json
import math
import pathlib
import sys
import urllib.error
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "gemeenten-kieskringen.js"
UA = {"User-Agent": "partij-starterkit/1.0"}

KIESRAAD_URL = ("https://data.overheid.nl/sites/default/files/dataset/a16f3352-c9ce-4831-a314-f989d442a258/"
                "resources/Verkiezingsuitslag%20Tweede%20Kamer%202025%20%28CSV%20Formaat%29.zip")
GRENZEN_URL = "https://cartomap.github.io/nl/wgs84/gemeente_{jaar}.topojson"
# Gangbare namen naast de officiële, zodat bezoekers hun gemeente vinden.
ROEPNAAM = {"'s-Gravenhage": "Den Haag", "'s-Hertogenbosch": "Den Bosch"}
TOLERANTIE = 0.002  # graden; groter = eenvoudiger kaart


def haal(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def kiesraad():
    """Geeft {CBS-code: (naam, kieskring)} en de openbare lichamen van Caribisch Nederland."""
    with zipfile.ZipFile(io.BytesIO(haal(KIESRAAD_URL))) as z:
        naam = next(n for n in z.namelist() if n.endswith("_uitslag.csv"))
        tekst = z.read(naam).decode("utf-8-sig")
    gemeenten, caribisch = {}, []
    for r in csv.DictReader(io.StringIO(tekst), delimiter=";"):
        code, kk = r["RegioCode"], r["OuderRegioCode"]
        if code.startswith("G") and code != "G9010":  # G9010: kiezers buiten Nederland
            gemeenten[code[1:]] = (r["Regio"], kk)
        elif code.startswith("O"):
            caribisch.append((r["Regio"], kk))
    return gemeenten, sorted(set(caribisch))


def vereenvoudig(pts, eps):
    if len(pts) < 4:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    lengte = math.hypot(dx, dy) or 1e-12
    verste, index = 0, 0
    for i in range(1, len(pts) - 1):
        p = pts[i]
        d = abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / lengte
        if d > verste:
            verste, index = d, i
    if verste <= eps:
        return [a, b]
    return vereenvoudig(pts[:index + 1], eps)[:-1] + vereenvoudig(pts[index:], eps)


def ring(r):
    # Gesloten ringen in twee helften splitsen, anders vallen begin en eind samen.
    h = len(r) // 2
    pts = vereenvoudig(r[:h + 1], TOLERANTIE)[:-1] + vereenvoudig(r[h:], TOLERANTIE)
    return [[round(x, 4), round(y, 4)] for x, y in pts]


def bogen(topo):
    """Decodeert de TopoJSON-bogen naar lijsten van (lon, lat)."""
    (sx, sy), (tx, ty) = topo["transform"]["scale"], topo["transform"]["translate"]
    uit = []
    for boog in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in boog:
            x, y = x + dx, y + dy
            pts.append((x * sx + tx, y * sy + ty))
        uit.append(pts)
    return uit


def samenvoegen(ringen, punten):
    """Voegt de ringen van alle gemeenten van één kieskring samen tot buitengrenzen.

    Een boog die twee keer voorkomt, ligt tussen twee gemeenten van dezelfde
    kieskring en valt weg. De overblijvende bogen worden aan elkaar geregen.
    """
    gebruik = {}
    for r in ringen:
        for b in r:
            gebruik[b if b >= 0 else ~b] = gebruik.get(b if b >= 0 else ~b, 0) + 1
    stukken = [punten[b] if b >= 0 else punten[~b][::-1]
               for r in ringen for b in r if gebruik[b if b >= 0 else ~b] == 1]
    per_begin = {}
    for s in stukken:
        per_begin.setdefault(s[0], []).append(s)
    gesloten = []
    while per_begin:
        begin = next(iter(per_begin))
        lijn = list(per_begin[begin].pop())
        if not per_begin[begin]:
            del per_begin[begin]
        while lijn[-1] != lijn[0] and lijn[-1] in per_begin:
            volgend = per_begin[lijn[-1]].pop()
            if not per_begin[lijn[-1]]:
                del per_begin[lijn[-1]]
            lijn += volgend[1:]
        if len(lijn) >= 4 and lijn[-1] == lijn[0]:
            gesloten.append(lijn)
    return gesloten


def vormen(gemeenten, jaar):
    topo = json.loads(haal(GRENZEN_URL.format(jaar=jaar)))
    punten = bogen(topo)
    per_kk = {}
    for g in next(iter(topo["objects"].values()))["geometries"]:
        code = g["properties"]["statcode"][2:]
        if code not in gemeenten:
            raise SystemExit(f"Gemeente {g['properties']['statnaam']} ({code}) staat niet in de Kiesraad-data. "
                             "Gebruik grenzen van hetzelfde jaar als de gemeentelijst.")
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        per_kk.setdefault(gemeenten[code][1], []).extend(r for p in polys for r in p)
    uit = []
    for kk in sorted(per_kk, key=lambda k: int(k[1:])):
        ringen = [ring(r) for r in samenvoegen(per_kk[kk], punten)]
        uit.append({"id": kk, "polys": [[r] for r in ringen if len(r) >= 4]})
    return uit


def main():
    jaar = sys.argv[1] if len(sys.argv) > 1 else "2026"
    gemeenten, caribisch = kiesraad()
    vrm = vormen(gemeenten, jaar)
    lijst = [(f"{n} ({ROEPNAAM[n]})" if n in ROEPNAAM else n, kk) for n, kk in gemeenten.values()]
    lijst = sorted(lijst + caribisch, key=lambda t: t[0].lstrip("'").lower())
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    OUT.write_text(
        "/* Gegenereerd door scripts/build_data.py. Niet met de hand aanpassen. */\n"
        f"const GEMEENTEN={js([list(g) for g in lijst])};\n"
        f"const VORMEN={js(vrm)};\n", encoding="utf-8")
    print(f"{len(gemeenten)} gemeenten + {len(caribisch)} openbare lichamen, "
          f"{len(vrm)} kieskringen op de kaart -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as fout:
        raise SystemExit(f"Ophalen mislukt ({fout.code} bij {fout.url[:60]}...). "
                         "Probeer later opnieuw. Het bestaande databestand is niet aangepast.")
