# Ontwikkelversie – oorspronkelijke documentatie

Deze tekst betreft de wijkcalculator en moet vóór landelijke publicatie worden herzien. Analytics is in deze ontwikkelversie uitgeschakeld.

# Rekenmethodiek

## Uitgangspunten
Startwaarden zijn illustratief, geen gemeten wijkgemiddelden. Woonoppervlak standaard 150 m²; warmteverbruik 25,7 GJ/jaar; tapwater 8 GJ/jaar. De knop Schat warmteverbruik gebruikt tapwater + 22 × woonoppervlak / 186. Gebruik bij voorkeur de eigen jaarafrekening. Tariefjaar standaard 2027; controleer tarieven bij de leverancier. Afkoppelkosten zijn een ingevoerd ACM-maximum, geen offerte.

## Energie
1 GJ = 277,7778 kWh. Ruimtewarmte = totale warmte minus tapwater. Bij uitbreiding wordt extra oppervlakte maal extra warmtevraag toegevoegd vanaf het gekozen jaar. Stroomvraag = ruimtewarmte / seizoensrendement + tapwater / tapwaterrendement + hulp- en koelstroom. Eigen zonnestroom en batterijlevering verminderen netafname; gemiste terugleververgoeding en batterijverlies tellen mee. EMS-korting geldt alleen voor netstroom.

## Investering en exploitatie
Bruto investering omvat installatie, bron, afkoppeling, overige werkzaamheden, vergunning en aanvullende apparatuur. Collectieve korting geldt voor installatie bij meerdere deelnemers; gedeelde bodembron wordt gelijk verdeeld. Netto investering = maximaal nul of bruto minus subsidie, waarbij de netto investering niet negatief kan worden. Jaarlijkse exploitatie omvat stroom, onderhoud, extra vaste stroomkosten en eventueel werkelijk vermeden koelkosten. Vervangingen worden op de ingevoerde levensduur geboekt, behalve op het laatste rekenjaar.

## ISDE
isde.js bevat de parameters voor 2026 en 2027. De automatische vermogensschatting gebruikt ruimtewarmte gedeeld door 1800 vollasturen, afgerond naar boven en begrensd op 2–20 kW. Dit is geen warmteverliesberekening. Exact ingevoerd meldcodebedrag heeft voorrang. De huidige code gebruikt bouwjaar vóór 2019 of vergunningsaanvraag vóór 1 juli 2018 als indicatieve toets; dit is geen volledige wettelijke toets. Bij onbekende overige voorwaarden kan een voorwaardelijke subsidie worden meegerekend. PVT wordt naar het type warmtepomp behandeld. De parameters en bonussen zijn nog niet onafhankelijk gevalideerd; controleer altijd de officiële meldcode en voorwaarden.

## Financiële uitkomsten
Stadswarmte = warmteverbruik × variabel tarief + vaste kosten. Jaarlijkse kasstroom = vermeden warmtekosten minus exploitatie en vervangingen, eventueel minus leningbetalingen. Financiering gebruikt maandelijkse annuïteiten op basis van effectieve jaarrente; resterende schuld wordt aan het einde verwerkt. Terugverdientijd is het eerste jaar met niet-negatieve cumulatieve kasstroom. Netto contante waarde verdisconteert jaarlijkse kasstromen. Totale kosten omvatten investering, exploitatie, vervanging en eventueel financiering. Geen restwaarde, fiscale effecten of uitbetalingstermijn subsidie gemodelleerd.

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
