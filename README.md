# Partij-starterkit (Nederland)

Een kleine, statische website om een nieuwe politieke partij in Nederland op het stembiljet te krijgen. Kopieer hem, zet je eigen naam en kleuren in `config.js`, en je hebt:

- **Programma**: een campagnepagina met kernpunten (voorlopige tekst om te vervangen).
- **Steun ons**: een formulier waarmee sympathisanten hun steun beloven. Uit de gemeente volgt automatisch de kieskring.
- **Teken op het gemeentehuis**: een stappenplan voor de echte ondersteuningsverklaring: wanneer, wat meenemen, een agenda-afspraak, en een knop "Ik heb getekend" voor de teller.
- **Opvolging**: de wettelijke voorwaarden als checklist, een kaart van de twintig kieskringen en de stand per kieskring, voor Provinciale Staten en de Tweede Kamer.

Geen framework, geen build-stap: één HTML-bestand, een configuratiebestand en een databestand.

Dit is de Nederlandse tegenhanger van de Belgische starterkit. Het grootste verschil: in Nederland kan een kiezer niet online tekenen. De ondersteuningsverklaring wordt persoonlijk afgelegd op het gemeentehuis van de eigen gemeente.

## Belangrijk: wat telt wettelijk wel en niet

Een belofte op deze website is **geen ondersteuningsverklaring**. Wettelijk telt alleen:

- **De ondersteuningsverklaring (model H 4)**, door de kiezer getekend op het gemeentehuis van de gemeente waar hij of zij ingeschreven staat, met een geldig identiteitsbewijs, ten overstaan van een ambtenaar. Op het formulier staat de kandidatenlijst van de partij, dus die lijst moet klaar zijn voor de termijn opent.

Deze site verzamelt dus *steunbeloftes*: mensen van wie je weet in welke kieskring ze stemmen, en die je het formulier en een herinnering stuurt zodra ze kunnen tekenen. De teller op de opvolgpagina telt alleen wie laat weten dat hij of zij echt getekend heeft.

## Voorwaarden in het kort

| | Tweede Kamer | Provinciale Staten |
|---|---|---|
| Ondersteuningsverklaringen | 30 per kieskring, 10 in kieskring 20 (Bonaire) | 30 per kieskring |
| Waarborgsom | 11.250 euro | 1.125 euro |
| Waarborgsom terug | bij 75 procent van de kiesdeler | bij 75 procent van de kiesdeler |

- **Partijnaam registreren.** Alleen een vereniging met volledige rechtsbevoegdheid (notariële akte, inschrijving bij de KvK) kan een aanduiding laten registreren, uiterlijk de 42e dag voor de kandidaatstelling. Daarvoor geldt een waarborgsom van 450 euro, die je terugkrijgt als je een geldige lijst inlevert.
- **Ondersteuningsverklaringen.** Vanaf 14 dagen voor de kandidaatstelling tot en met die dag. Eén verklaring per kiezer, niet in te trekken. Partijen met zetels uit de vorige verkiezing zijn vrijgesteld.
- **Kandidatenlijst.** Voor de Tweede Kamer hoogstens 50 kandidaten voor een nieuwe partij. Per kandidaat een instemmingsverklaring (model H 9) en een kopie van het identiteitsbewijs. De Kiesraad biedt de software OSV2020-PP om alle formulieren te maken.
- **Inleveren.** Op de dag van kandidaatstelling, tussen 9 en 17 uur, bij het centraal stembureau (de Kiesraad voor de Tweede Kamer).

### Eerstvolgende verkiezing: Provinciale Staten 2027

| Wat | Wanneer |
|---|---|
| Registratie partijnaam | uiterlijk maandag 21 december 2026 |
| Waarborgsom betalen | uiterlijk maandag 18 januari 2027 |
| Ondersteuningsverklaringen tekenen | 18 januari tot en met 1 februari 2027 |
| Dag van kandidaatstelling | maandag 1 februari 2027 |
| Stemming | woensdag 17 maart 2027 (samen met de waterschappen) |

Een provincie kan zich voor de Statenverkiezing in meer kieskringen opdelen; de site gaat uit van de kieskringen van de Tweede Kamer. Controleer alles bij de bron voor je erop rekent:
[Kiesraad: kandidaatstelling Tweede Kamer](https://www.kiesraad.nl/verkiezingen/tweede-kamer/kandidaatstelling),
[Kiesraad: kandidaatstelling Provinciale Staten](https://www.kiesraad.nl/verkiezingen/provinciale-staten/kandidaatstelling) en
[Rijksoverheid: hoe richt ik een politieke partij op?](https://www.rijksoverheid.nl/onderwerpen/democratie/vraag-en-antwoord/hoe-richt-ik-een-politieke-partij-op).

## Aan de slag

```bash
git clone <url-van-deze-repo> mijn-partij
cd mijn-partij
python3 -m http.server 8000
```

Open daarna http://localhost:8000. (Rechtstreeks `index.html` openen werkt ook in de meeste browsers.)

### Aanpassen

| Wat | Waar |
|---|---|
| Naam, logo-letter, kleuren, contactadres | `PARTIJ` in `config.js` |
| Verkiezingen, data, termijn en drempels | `VERKIEZINGEN` en `STANDAARD` in `config.js` |
| Namen en gebied van de kieskringen | `KK` in `config.js` |
| Afsprakenpagina's van gemeenten | `AFSPRAAK` in `config.js` |
| Checklist met voorwaarden | `CHECK` in `config.js` |
| Voorbeeldtellingen (vervangen door echte cijfers) | `VOORBEELD` in `config.js` |
| Programmatekst | sectie `v-programma` in `index.html` |

### Gemeenten en kaart opnieuw genereren

`data/gemeenten-kieskringen.js` bevat alle 342 gemeenten van 2026 plus Bonaire, Sint Eustatius en Saba, met hun kieskring, en de kieskringgrenzen voor de kaart. Bij gemeentelijke herindelingen:

```bash
python3 scripts/build_data.py 2027
```

Het jaartal kiest de gemeentegrenzen. Het script stopt als een gemeente niet in de kieskringindeling van de Kiesraad staat; pas dan in het script de bron aan naar de uitslag van een recentere verkiezing.

### Online zetten

Elke statische host werkt. Met GitHub Pages: *Settings → Pages → Deploy from a branch → main / root*.

## Wat nog ontbreekt

- **Een backend.** Beloftes en meldingen blijven nu in de browser van de bezoeker (localStorage), en de tellers combineren die met voorbeeldcijfers. Voor echt gebruik heb je een databank nodig, plus een bevestigingsmail zodat elke belofte bij een echt persoon hoort.
- **Het formulier versturen.** Kiezers hebben het ondersteuningsformulier met jullie kandidatenlijst nodig. Maak het met OSV2020-PP en mail het naar wie steun beloofde.
- **Privacyverklaring.** Je verwerkt persoonsgegevens en een politieke voorkeur, een bijzondere categorie onder de AVG. Zorg voor een privacyverklaring en een duidelijke toestemming voor je live gaat.

## Bronnen en licenties

- Code: MIT, zie `LICENSE`.
- Gemeenten per kieskring: open data van de [Kiesraad](https://data.overheid.nl/dataset/verkiezingsuitslag-tweede-kamer-2025) bij de Tweede Kamerverkiezing 2025 (CC0).
- Gemeentegrenzen: CBS en PDOK (CC BY 4.0), via [cartomap/nl](https://github.com/cartomap/nl).
- Lettertypes: Archivo en Inter via Google Fonts (OFL).
