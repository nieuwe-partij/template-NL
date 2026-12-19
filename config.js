/*
 * config.js: alles wat je aanpast om deze site voor je eigen partij te gebruiken.
 * De pagina (index.html) leest enkel deze waarden; je hoeft de HTML niet te doorzoeken.
 */
const PARTIJ={
  naam:'Nieuwe Partij',        // naam of werktitel, verschijnt overal op de site
  initiaal:'N',                // letter in het logo
  kleur:'#2338c9',             // hoofdkleur
  accent:'#ff5a3c',            // accentkleur (knoppen, drempel gehaald)
  contact:'info@voorbeeld.nl'  // contactadres in de footer
};

/*
 * De verkiezingen die de site opvolgt. 'drempel' is het aantal ondersteuningsverklaringen
 * per kieskring; een kieskring die ontbreekt in 'uitzondering' volgt de drempel,
 * null betekent: geen kieskring voor deze verkiezing.
 * 'termijn' is de periode waarin kiezers op het gemeentehuis kunnen tekenen.
 */
const VERKIEZINGEN={
  ps:{naam:'Provinciale Staten',kort:'Provinciale Staten',datum:'2027-03-17',
      kandidaatstelling:'2027-02-01',termijn:['2027-01-18','2027-02-01'],
      drempel:30,uitzondering:{K20:null}},
  tk:{naam:'Tweede Kamer',kort:'Tweede Kamer',datum:null,
      kandidaatstelling:null,termijn:null,
      drempel:30,uitzondering:{K20:10}}};
const STANDAARD='ps';          // verkiezing die de tekenpagina's gebruiken

/* ---------- De twintig kieskringen (Kieswet, tabel bij artikel E 1) ---------- */
const KK={
  K1:{n:'Groningen',gebied:'provincie Groningen'},
  K2:{n:'Leeuwarden',gebied:'provincie Fryslân'},
  K3:{n:'Assen',gebied:'provincie Drenthe'},
  K4:{n:'Zwolle',gebied:'provincie Overijssel'},
  K5:{n:'Lelystad',gebied:'provincie Flevoland'},
  K6:{n:'Nijmegen',gebied:'zuidwestelijk Gelderland'},
  K7:{n:'Arnhem',gebied:'rest van Gelderland'},
  K8:{n:'Utrecht',gebied:'provincie Utrecht'},
  K9:{n:'Amsterdam',gebied:'gemeente Amsterdam'},
  K10:{n:'Haarlem',gebied:'zuidelijk Noord-Holland'},
  K11:{n:'Den Helder',gebied:'noordelijk Noord-Holland'},
  K12:{n:'Den Haag',gebied:'gemeente Den Haag'},
  K13:{n:'Rotterdam',gebied:'gemeente Rotterdam'},
  K14:{n:'Dordrecht',gebied:'zuidelijk Zuid-Holland'},
  K15:{n:'Leiden',gebied:'noordelijk Zuid-Holland'},
  K16:{n:'Middelburg',gebied:'provincie Zeeland'},
  K17:{n:'Tilburg',gebied:'westelijk Noord-Brabant'},
  K18:{n:"'s-Hertogenbosch",gebied:'oostelijk Noord-Brabant'},
  K19:{n:'Maastricht',gebied:'provincie Limburg'},
  K20:{n:'Bonaire',gebied:'Bonaire, Sint Eustatius en Saba'}};
/* Voorbeeldcijfers: vervang door echte tellingen (databank). */
const VOORBEELD={K1:12,K2:7,K3:19,K4:22,K5:31,K6:9,K7:26,K8:34,K9:41,K10:17,
  K11:5,K12:28,K13:13,K14:8,K15:21,K16:3,K17:11,K18:30,K19:6,K20:0};
/* Pagina van je gemeente om een afspraak te maken, per gemeente (optioneel).
   Bv. {'Utrecht':'https://www.utrecht.nl/...'}. Zonder link verwijst de site naar de Kiesraad. */
const AFSPRAAK={};

const CHECK=[
 {g:'Partij en naam',items:[
  ['vereniging','Vereniging met volledige rechtsbevoegdheid oprichten','Statuten bij notariële akte, inschrijving bij de Kamer van Koophandel. Alleen zo’n vereniging kan een partijnaam laten registreren.'],
  ['registratie','Partijnaam (aanduiding) registreren bij de Kiesraad','Uiterlijk de 42e dag voor de kandidaatstelling. Voor Provinciale Staten 2027: uiterlijk 21 december 2026. Waarborgsom van 450 euro, terug na een geldige lijst.'],
  ['logo','Logo meesturen','Het logo staat dan boven de lijst op het stembiljet.'],
  ['gemachtigde','Gemachtigde en plaatsvervanger aanwijzen','Zij tekenen de machtiging om de partijnaam boven de lijst te plaatsen (model H 3-1).']]},
 {g:'Kandidatenlijst',items:[
  ['kandidaten','Kandidaten kiezen en volgorde vastleggen','Tweede Kamer: hoogstens 50 kandidaten per lijst voor een nieuwe partij. De lijst mag per kieskring verschillen.'],
  ['verkiesbaar','Kandidaten voldoen aan de verkiesbaarheid','Nederlander, minstens 18 jaar, niet uitgesloten van het kiesrecht. Statenleden moeten bij hun benoeming in de provincie wonen.'],
  ['instemming','Instemmingsverklaring en kopie ID van elke kandidaat','Model H 9, per kandidaat getekend.'],
  ['osv','Lijst opmaken met OSV2020-PP','De software van de Kiesraad maakt de formulieren aan. De lijst moet klaar zijn voor de termijn opent: kiezers tekenen een verklaring (model H 4) waarop onze kandidatenlijst staat.']]},
 {g:'Ondersteuningsverklaringen',items:[
  ['drempel','30 verklaringen in elke kieskring waar we meedoen','Tweede Kamer: 30 per kieskring, 10 in kieskring Bonaire. Provinciale Staten: 30 per kieskring.'],
  ['gemeentehuis','Kiezers tekenen op het gemeentehuis','In de eigen gemeente, met een identiteitsbewijs, ten overstaan van een ambtenaar. Digitaal tekenen kan niet.'],
  ['termijn','Binnen de termijn','Vanaf 14 dagen voor de kandidaatstelling tot en met die dag. Voor 2027: 18 januari tot en met 1 februari.'],
  ['eenmaal','Elke kiezer tekent maar één verklaring','Voor één partij per verkiezing; intrekken kan niet. Kandidaten mogen zelf ook tekenen.']]},
 {g:'Waarborgsom en indienen',items:[
  ['waarborg','Waarborgsom betalen','Tweede Kamer: 11.250 euro, Provinciale Staten: 1.125 euro. Uiterlijk 14 dagen voor de kandidaatstelling. Terug bij 75 procent van de kiesdeler.'],
  ['inleveren','Lijsten inleveren op de dag van kandidaatstelling','Tussen 9 en 17 uur bij het centraal stembureau. Voor Provinciale Staten 2027: maandag 1 februari.'],
  ['herstel','Verzuimen herstellen','Na het onderzoek van de lijsten zijn er twee dagen om fouten te herstellen.'],
  ['giften','Giften en financiën bijhouden','Volgens de Wet financiering politieke partijen. Controleer de regels bij het ministerie van BZK.']]}];
