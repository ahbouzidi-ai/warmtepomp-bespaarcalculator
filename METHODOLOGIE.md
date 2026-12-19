# Rekenmethodiek

## Uitgangspunten
Broncontrole op 19 december 2026. Vul bij voorkeur uw eigen contract en jaarverbruik in.

- [Milieu Centraal over gemiddeld gebruik](https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/gemiddeld-energieverbruik/) noemt 1.040 m³ gas. Als grove referentie rekenen we dit volledig toe aan verwarming inclusief tapwater. Met 9,77 kWh/m³ bovenwaarde en een aangenomen rendement van 90% is dat circa 9.145 kWh of 32,92 GJ. Corrigeer uw eigen invoer voor koken.
- [Milieu Centraal over volledige warmtepompen](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/) gebruikt voor 2026–2040 € 1,37/m³, € 0,21/kWh en circa € 360 vervallende vaste gaskosten. Prijsgroei begint op nul. Bij behoud van gas vervalt het vastrecht niet.
- [ACM](https://consument.acm.nl/stadsverwarming-en-blokverwarming/warmtetarieven) geeft maxima voor een standaard aansluiting met verwarming en tapwater. In 2027 rekenen we € 59,31/GJ en € 683,95 + € 35,51 + € 184,08 per jaar. In 2026 € 40,97/GJ en € 615,66 + € 33,73 + € 178,51. Definitieve afsluiting maximaal € 1.180,09 respectievelijk € 3.904,26. Het wijkprofiel gebruikt afwijkende contractprijzen. Controleer of de maxima op uw levering van toepassing zijn.

## Schatting op verzoek
Tapwater (aanname 8 GJ) plus m² × 24,92/150 GJ × woningfactor × labelfactor. Het wijkprofiel gebruikt 22/186 GJ per m². Onbekend telt als 1. Appartement, tussenwoning, hoekwoning, twee-onder-een-kap en vrijstaand gebruiken respectievelijk 0,8 / 0,95 / 1,1 / 1,15 / 1,35. A++++ tot en met G gebruiken 0,4 / 0,45 / 0,5 / 0,6 / 0,7 / 0,85 / 1 / 1,15 / 1,3 / 1,45 / 1,6. Dit zijn ongetoetste modelaannames. Type en label kunnen deels dezelfde eigenschappen weerspiegelen. Oppervlak, tapwater, installatieprijzen, levensduur, rendementen en financiële scenario’s zijn instelbare voorbeelden.

## Energie
1 GJ = 277,7778 kWh. Ruimtewarmte = totale warmte minus tapwater. Bij uitbreiding wordt extra oppervlakte maal extra warmtevraag toegevoegd vanaf het gekozen jaar. Stroomvraag = ruimtewarmte / seizoensrendement + tapwater / tapwaterrendement + hulp- en koelstroom. Eigen zonnestroom en batterijlevering verminderen netafname; gemiste terugleververgoeding en batterijverlies tellen mee. EMS-korting geldt alleen voor netstroom.

## Investering en exploitatie
Bruto investering omvat installatie, bron, afkoppeling, overige werkzaamheden, vergunning en aanvullende apparatuur. Collectieve korting geldt voor installatie bij meerdere deelnemers; gedeelde bodembron wordt gelijk verdeeld. Netto investering = het maximum van nul en bruto minus subsidie, waarbij de netto investering niet negatief kan worden. Jaarlijkse exploitatie omvat stroom, onderhoud, extra vaste stroomkosten en eventueel werkelijk vermeden koelkosten. Vervangingen worden op de ingevoerde levensduur geboekt, behalve op het laatste rekenjaar.

Vermeden airco-aanschaf verhoogt de kasstroom op tijdstip nul en verlaagt de vergelijkingskosten. De lening blijft gebaseerd op de netto warmtepompinvestering. Handmatig ingevoerde jaarlijkse koelkosten volgen de inflatie. Extra koelstroom telt mee bij de stroomvraag. Vergelijk alleen gelijkwaardig comfort en vermijd dubbeltelling.

## ISDE
[RVO wijzigingen 2027](https://www.rvo.nl/subsidies-financiering/isde/isde-wat-wijzigt-er-2027) bevestigt voor lucht-water € 120/kW, € 250 A+++ en € 200 voor geschikte slimme aansturing. De A+++-bonus voor bodem blijft € 225. Het bestand isde.js bevat de parameters voor 2026 en 2027. De automatische vermogensschatting gebruikt ruimtewarmte gedeeld door 1800 vollasturen, afgerond naar boven en begrensd op 2–70 kW. Dit is geen warmteverliesberekening. Exact ingevoerd meldcodebedrag heeft voorrang. De huidige code gebruikt bouwjaar vóór 2019 of vergunningsaanvraag vóór 1 juli 2018 als indicatieve toets; dit is geen volledige wettelijke toets. Bij onbekende overige voorwaarden kan een voorwaardelijke subsidie worden meegerekend. PVT wordt naar het type warmtepomp behandeld. De parameters en bonussen zijn nog niet onafhankelijk gevalideerd; controleer altijd de officiële meldcode en voorwaarden.

## Financiële uitkomsten
Gasverbruik = nuttige kWh / (9,77 × ketelrendement als fractie). Elektrisch verbruik = nuttige kWh / huidig seizoensrendement. Beide gebruiken hun eigen tarief, inclusief uitbreiding. Bij elektrische verwarming beweegt de referentie mee met de stroomprijs. Bestaande stroom wordt tegen netprijs gewaardeerd. Warmtenet = warmteverbruik × variabel tarief + vaste kosten. Jaarlijkse kasstroom = vermeden warmtekosten minus exploitatie en vervangingen, eventueel minus leningbetalingen. Financiering gebruikt maandelijkse annuïteiten op basis van effectieve jaarrente; resterende schuld wordt aan het einde verwerkt. Terugverdientijd is het eerste jaar met niet-negatieve cumulatieve kasstroom. Netto contante waarde verdisconteert jaarlijkse kasstromen. Totale kosten omvatten investering, exploitatie, vervanging en eventueel financiering. Geen restwaarde, fiscale effecten of uitbetalingstermijn subsidie gemodelleerd.

## Scenario's
Optimistisch: warmteprijs +15%, stroomprijs −15%, investering −10%, rendement +10%; pessimistisch omgekeerd. Gevoeligheid: warmteprijs, stroomprijs en afkoppelkosten afzonderlijk ±20%. Geen voorspellingen.

## Bronnen
- [ACM warmtetarieven](https://www.acm.nl/nl/energie/warmte-en-koude/warmtetarieven/tarieven-warmte-en-koude)
- [Vattenfall tarieven](https://www.vattenfall.nl/stadsverwarming/tarieven/)
- [RVO ISDE](https://www.rvo.nl/subsidies-financiering/isde/woningeigenaren/warmtepomp)
- [RVO meldcodelijsten](https://www.rvo.nl/subsidies-financiering/isde/meldcodelijsten)
- [Warmtefonds](https://www.warmtefonds.nl/particulieren/actuele-rentetarieven)
- [Rotterdam bodemenergie](https://www.rotterdam.nl/bodemenergie)

De huidige versie heeft geen volledige onafhankelijke financiële, technische of beveiligingsvalidatie ondergaan.


## Bevestiging contracttarieven
Vattenfall CW4 contractoverzicht van 17 december 2026 bevestigt inclusief btw: 2026 € 40,970600/GJ en € 487,28/jaar vast; 2027 € 56,499982/GJ en € 503,36/jaar vast (gebruiksonafhankelijk, meting en afleverset). Alleen tarieven overgenomen; het persoonlijke document is niet gepubliceerd. Afkoppelkosten staan niet in dit overzicht.

## Automatisch koelvoordeel vanaf alpha.7

Geef de nuttige koude in kWh per jaar op, standaard nul. Deel deze door het seizoensrendement voor de stroomvraag. De voorbeeldrendementen zijn 5 voor airco, 4 voor lucht-water, 12 voor passieve bodemkoeling en 5 voor PVT. Dit zijn instelbare scenarioaannames. Controleer of de installatie daadwerkelijk kan koelen en gebruik gegevens van uw leverancier.

Bij de keuze **Airco gebruiken** volgt de vermeden aircostroom de netprijs inclusief scenario en jaarlijkse stroomprijsontwikkeling. De meerkosten van warmtepompkoeling zijn het verschil tussen de stroomrekening met en zonder koeling, inclusief PV, batterij en EMS. Het netto verschil zit al in de exploitatie en werkt door in kasstromen, NCW en terugverdientijd. Het kan negatief zijn.

Een eigen jaarlijkse vergoeding volgt de inflatie. Een eigen stroomverbruik of vergoeding vervangt alleen de bijbehorende automatische waarde, ook bij nul. Maak het veld leeg om weer automatisch te rekenen. Een vervallen aankoop blijft een afzonderlijk offertebedrag bij aanvang.
