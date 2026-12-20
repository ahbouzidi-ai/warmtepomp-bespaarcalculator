# Rekenmethodiek

## Uitgangspunten
Broncontrole op 19 december 2026. Vul bij voorkeur uw eigen contract en jaarverbruik in.

- [Milieu Centraal over gemiddeld gebruik](https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/gemiddeld-energieverbruik/) noemt 1.040 m³ gas. Als grove referentie rekenen we dit volledig toe aan verwarming inclusief tapwater. Met 9,77 kWh/m³ bovenwaarde en een aangenomen rendement van 90% is dat circa 9.145 kWh of 32,92 GJ. Corrigeer uw eigen invoer voor koken.
- [Milieu Centraal over volledige warmtepompen](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/) gebruikt voor 2026–2040 € 1,37/m³, € 0,21/kWh en circa € 360 vervallende vaste gaskosten. Prijsgroei begint op nul. Bij behoud van gas vervalt het vastrecht niet.
- [ACM](https://consument.acm.nl/stadsverwarming-en-blokverwarming/warmtetarieven) geeft maxima voor een standaard aansluiting met verwarming en tapwater. In 2027 rekenen we € 59,31/GJ en € 683,95 + € 35,51 + € 184,08 per jaar. In 2026 € 40,97/GJ en € 615,66 + € 33,73 + € 178,51. Definitieve afsluiting maximaal € 1.180,09 respectievelijk € 3.904,26. Het wijkprofiel gebruikt afwijkende contractprijzen. Controleer of de maxima op uw levering van toepassing zijn.

## Automatische schatting

Een wijziging van het huidige woonoppervlak, woningtype of woninglabel activeert de schatting. Een eigen verbruik blijft per verwarmingsvorm behouden. De afzonderlijke indicatie blijft meerekenen. Met **Gebruik deze schatting** neemt u de indicatie over. Het wijkprofiel behoudt de oorspronkelijke regel. Landelijk gebruiken we waar mogelijk de woninggroepen van [Milieu Centraal](https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/gemiddeld-energieverbruik/). Oud betekent vóór 1992. Klein is onder 100 m², middelgroot 100 tot 150 m² en groot vanaf 150 m².

Voor één bewoner rekenen we bij een klein appartement met 550 m³ (nieuw) of 690 m³ (oud), bij een oude tussen-, hoek- of twee-onder-een-kapwoning met 850 m³ (klein) of 1.010 m³ (middelgroot). Bij meerdere bewoners gebruiken we 860 m³ voor een oud klein appartement. Oude tussen- en hoekwoningen gebruiken 1.000, 1.110 of 1.520 m³ in oplopende grootte, een nieuwe middelgrote woning 900 m³ en een oude grote vrijstaande woning 1.850 m³. Na omzetting naar nuttige warmte trekken we 8 GJ af en corrigeren we alleen de ruimtewarmte voor het eventuele label. Daarna tellen we het gekozen tapwater op. De klassegrenzen geven sprongen en het label kan met het bouwjaar overlappen.

Bij ontbrekende profielgegevens rekenen we met tapwater (aanname 8 GJ) plus m² × 24,92/150 GJ × woningfactor × labelfactor. Het wijkprofiel gebruikt 22/186 GJ per m². Onbekend telt als 1. Appartement, tussenwoning, hoekwoning, twee-onder-een-kap en vrijstaand gebruiken respectievelijk 0,8 / 0,95 / 1,1 / 1,15 / 1,35. A++++ tot en met G gebruiken 0,4 / 0,45 / 0,5 / 0,6 / 0,7 / 0,85 / 1 / 1,15 / 1,3 / 1,45 / 1,6. Dit zijn ongetoetste modelaannames. Type en label kunnen deels dezelfde eigenschappen weerspiegelen. Oppervlak, tapwater, installatieprijzen, levensduur, rendementen en financiële scenario’s zijn instelbare voorbeelden.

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

## Koeling vanaf alpha.8

Geen behoefte rekent zonder koeling. Extra comfort rekent alleen de extra stroom. Bij een bestaande airco vervalt geen aanschaf. Bij een nieuwe airco telt de vermeden aankoop nu mee, buiten de lening. Controleer of de warmtepomp werkelijk gelijkwaardig koelt. Zet kosten die blijven bestaan op nul in de velden voor vermeden kosten.

### Uitgangspunten op 19 december 2026

- [Milieu Centraal](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/airco-en-ventilatoren/) geeft voor één kamer 80 kWh stroom per 110 gebruiksuren en een levensduur van 12 tot 15 jaar. Bij een aangenomen SEER van 5 komt dit neer op 400 kWh koude. Het voorbeeld gebruikt 15 jaar en bij een bestaand toestel een geschatte resterende 8 jaar.
- [Aircobrabant](https://aircobrabant.nl/) vermeldt € 2.100 inclusief btw en standaardmontage voor een Daikin Sensira van 3,5 kW. Voor vervanging gebruiken we dezelfde prijs als afzonderlijk aanpasbare aanname.
- [Aircoplan](https://aircoplan.nl/onderhoud/) noemt € 11,98 per maand inclusief btw voor Brons met jaarlijkse onderhoudsbeurt. Dat is € 143,76 per jaar. Deze commerciële prijsvoorbeelden zijn geen landelijke gemiddelden. Controleer uw offerte, aantal kamers en contract.

### Berekening

Lege koelbehoefte gebruikt (400 + 500 × extra kamers) × huidig woonoppervlak / 150 × typefactor × labelfactor, afgerond op hele kWh koude. Onbekend telt als 1. Appartement tot vrijstaand gebruiken 0,9 / 0,95 / 1,05 / 1,1 / 1,15 in schermvolgorde. A++++ tot G gebruiken 0,85 / 0,85 / 0,9 / 0,9 / 0,95 / 0,98 / 1 / 1,03 / 1,06 / 1,09 / 1,12. Dit zijn ongetoetste correcties. Zonwering, glas, ventilatie en gebruik kunnen meer invloed hebben. Gebruik bij voorkeur de werkelijke koelvraag. Een eigen waarde, ook nul, vervangt de schatting.

Stroom is koude gedeeld door koelrendement. De voorbeeldrendementen zijn 5 voor airco, 4 voor lucht-water, 12 voor passieve bodemkoeling en 5 voor PVT. Vermeden aircostroom volgt de netprijs. Extra koelstroom kost het verschil tussen de stroomrekening met en zonder koeling, inclusief PV, batterij en EMS. Het netto jaarvoordeel omvat ook vermeden onderhoud. Een handmatig jaarbedrag per techniek vervangt alleen de vermeden stroomkosten. Dat bedrag, onderhoud en vervanging volgen de inflatie.

De eerste vermeden vervanging valt na de levensduur of resterende levensduur. Daarna herhaalt deze zich per volledige levensduur, behalve in het slotjaar. De bedragen zijn verwerkt in kasstromen, totale kosten en NCW. De tabel toont de som van vervangingen zonder discontering. Bij herstel uit alpha.7 wordt aircogebruik zonder ingevulde positieve aanschaf als bestaande airco geïnterpreteerd. Controleer die keuze en de bedragen. Eerder niet opgegeven onderhoud en vervanging blijven bij oude aircovergelijkingen op nul.

## Aanvullingen bèta

- [Milieu Centraal](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/) noemt inclusief installatie en btw € 12.000 voor lucht-water (8 kW), € 30.000 voor bodem en € 35.000 voor PVT (beide 6 kW). Opsplitsing, aanvullend werk, onderhoud en rendementen blijven voorbeelden. De offerte is leidend. Vanaf beta.7 blijft de bodemprijs hier een vergelijkingswaarde. Vanaf beta.10 komt alleen bij PVT standaard € 1.000 voor overig werk boven op de prijs. Zet dit op nul als de offerte alles omvat.
- Bij aardgas tellen ketelstroom en onderhoud mee vanaf jaar één. Een ketel bij aanvang verhoogt de vermeden kosten direct. Latere vervangingen volgen de opgegeven eerste termijn en levensduur, exclusief het slotjaar. Zonder ingevoerde bedragen is er geen voordeel. De prijs van de ketel en onderhoud volgen de inflatie. De toelage voor de pomp is begrensd op de bruto investering.
- Twee kamers gebruiken als basis 180 kWh stroom van een multisplit volgens Milieu Centraal, dus 900 kWh koude bij SEER 5. Voor meer kamers extrapoleren we met 500 kWh koude per extra kamer. [Aircobrabant](https://aircobrabant.nl/multi-split-aircos/2-binnenunits/) noemt € 4.080 inclusief montage voor twee binnenunits. Voor meer kamers blijft dit het voorbeeldbedrag totdat u een offerte invult. Actieve koeling gebruikt standaard 4 voor lucht-water en bodem of 5 voor PVT. Passief gebruikt 12. Controleer technische geschiktheid en werkelijk rendement.
- De rangschikking neemt de hoogste positieve NCW in het basisscenario, met lening zodra financiering is gekozen. Het bereik omvat de drie gecombineerde scenario’s. De afzonderlijke gevoeligheidstabel rekent zonder financiering. De kosten van behouden verwarming bevatten eventuele ketelaankopen. De warmtepompkosten zijn verminderd met de vermeden aircokosten.

## Koeling en afgiftesysteem vanaf Beta.6

De koeltechniek (actief, passief of bij bodem gecombineerd) en de afgifte (vloer of convectoren) zijn afzonderlijke keuzes. Geen behoefte aan koeling schakelt alle koelposten uit, ook bij eerder opgeslagen invoer. Controleer of het gekozen toestel koeling ondersteunt. Bij onbekende afgifte veronderstellen we geen nieuwe convectoren en tonen we een waarschuwing.

- Nieuwe fancoils kosten in het fictieve voorbeeld € 1.000 per stuk inclusief montage plus € 375 voor leidingwerk en condensafvoer. Het aantal volgt het aantal kamers tot de gebruiker zelf een aantal invult. Bestaande afgifte voegt geen aanschaf van fancoils toe. Regeling en koelmodule zijn per woning. De bedragen zijn aanpasbare rekenaannames uit het voorbeeld, geen landelijke marktprijzen.
- Deze meerkosten tellen één keer mee in de bruto investering, de financieringsgrondslag en de investeringsscenario’s. Ze verhogen de subsidie niet. Het verschil ten opzichte van de eerste gekozen techniek is informatief. De vermeden aircoaanschaf blijft buiten de lening.
- De extra ventilatorstroom is de som voor alle kamers. De meerprijs van alle koelstroom volgt uit de stroomkosten met en zonder koeling, inclusief PV, batterij en EMS. Voer geen ventilatorstroom in die al in het seizoensrendement of eigen stroomverbruik zit.
- Jaarvoordeel is de vermeden aircostroom en het vermeden airco-onderhoud min de extra stroomkosten en het aanvullende onderhoud. Het totale koelvoordeel telt daarbij de vermeden aircoaankoop en vervangingen op en trekt de extra investering en vervangingen van de afgifte af. Dit is een nominale som vóór financiering. De NCW en kasstromen verwerken de posten in het bijbehorende jaar.
- Een leeg vervangingsbedrag gebruikt alleen het aantal nieuwe convectoren maal de stukprijs. Leidingen blijven liggen. Voor een afwijkende offerte inclusief module vult u één totaalbedrag in. Het voorbeeld gebruikt een levensduur van 15 jaar. Onderhoud en vervangingen volgen de inflatie. In het slotjaar vindt geen vervanging plaats.
- Bij onvoldoende comfort vervallen voor die techniek alle vermeden aircokosten, ook handmatige waarden. Koeluitgaven blijven staan. De calculator geeft dan geen financiële winnaar aan. Bij onbevestigde gelijkwaardigheid blijven de voordelen voorwaardelijk.

### Bodemprijs vanaf beta.7

[PBL, concept Startanalyse 2025, § 4.10.1, tabel 21](https://www.pbl.nl/downloads/pbl-2025-concept-verdiepend-rapport-startanalyse-2025-5630pdf) en [CE Delft, tabel 2](https://www.pbl.nl/downloads/pbl-2025-cedelft-advies-validatiesessies-individuele-installaties-en-warmtenetten-5864pdf) geven modelkosten op prijspeil 2023 exclusief belastingen. Voor vermogen P in kW gebruiken we de volgende bedragen met eigen bodemlus.

| Scenario | Totaal 2023 in euro | Bij 6 kW inclusief btw, prijspeil 2025 |
| --- | --- | --- |
| Laag | 8.760 + 1.105 × P | € 19.871 |
| Midden | 10.617,50 + 1.340 × P | € 24.090 |
| Hoog | 12.475 + 1.575 × P | € 28.309 |

Midden is het rekenkundig gemiddelde. We vermenigvuldigen met 1,033 × 1,033 voor [algemene CBS-inflatie in 2024 en 2025](https://www.cbs.nl/nl-nl/nieuws/2026/03/inflatie-3-3-procent-in-2025) en met 1,21 voor btw. Installatieprijzen kunnen anders verlopen. De tabel is vóór subsidie, korting, uitbreiding, koelapparatuur en bijkomende posten. Verwijdering van de oude ketel zit al in het model. Vul overig werk alleen in voor aanvullende kosten.

We benaderen de installatie met de water-waterprijs zonder lus van € 9.000 tot € 11.000, midden € 10.000. Na omrekening ronden we totaal en installatie apart af op hele euro’s. Het verschil is een indicatie voor de bron. Bodemgesteldheid en boordiepte vereisen een lokale offerte. Bij een gedeelde bron vervangt de projectprijs gedeeld door minimaal twee woningen deze indicatie. Collectieve korting geldt alleen op de installatie. Splits bij korting de offerte om korting op de bron te voorkomen.

De automatische schatting gebruikt de huidige ruimtewarmte en 1.800 vollasturen. Eigen prijsvermogen staat los van ISDE. Boven 15 kW waarschuwen we uit voorzorg voor extrapolatie. Een eigen bedrag inclusief nul vervangt de raming per onderdeel.

### Uitbreiding bij bodem vanaf beta.8

De basisprijs geldt voor de huidige woning. We tellen extra m² × de ingevoerde warmtevraag (standaard 35 kWh/m² per jaar) bij de jaarlijkse ruimtewarmte op. Voor het toekomstige vermogen gebruiken we dezelfde 1.800 vollasturen en afronding naar boven, met het huidige prijsvermogen als minimum. De automatische meerprijs is het verschil tussen beide modelprijzen in hetzelfde prijsscenario. Bij gelijk afgerond vermogen is dat € 0. De vaste installatiecomponent verandert in dit model niet.

- In jaar 1 telt het verschil direct mee voor de investering. Het automatische subsidievermogen omvat de uitbreiding.
- Bij latere uitbreiding zonder voorbereiding telt het verschil in het uitbreidingsjaar mee, met inflatie. De raming houdt geen rekening met extra voorrijkosten, opnieuw boren of vervanging van de pomp. Vul de totale meerprijs uit de offerte in als die bekend is.
- Bij voorbereiding telt het verschil direct mee als meerprijs voor de bron. Eventuele aanpassing van de pomp later staat standaard op € 0. Beide posten zijn afzonderlijk te overschrijven. De pomp en automatische subsidie volgen bij installatie de huidige woning.

De extra warmtevraag start steeds in het uitbreidingsjaar. Een investering vooraf blijft meetellen als de uitbreiding buiten de looptijd valt. Ook bij eigen offertes en gedeelde bronnen gebruikt de automatische meerprijs de modelprijs voor een eigen bron. Vul het werkelijk verschuldigde aandeel per woning in. De kosten van de verbouwing zelf vallen buiten de vergelijking.

### Planning en offertegegevens vanaf beta.9

In de eenvoudige modus rekent de calculator vanaf jaar 1. De prijskaarten voor bodem tonen bij directe uitbreiding de grotere woning inclusief de eenmalige meerprijs. De gekozen meerprijs telt één keer mee in de bruto investering.

Voor een latere uitbreiding kan de gebruiker het beschikbare thermische vermogen en bij een modulerende pomp ook het minimum opgeven. Het maximum wordt vergeleken met de afgeronde toekomstige vermogensschatting. Een overschrijding geeft een waarschuwing. De calculator leidt daar geen vervangingsbedrag of wijziging in rendement uit af.

Bij een eigen bron vervangt het product van de opgegeven extra boormeters en de meterprijs de geschatte bronmeerprijs. De calculator bepaalt zelf geen boordiepte. Bij voorbereiding heeft een expliciete meerprijs bij start voorrang. Een eventuele pompaanpassing telt mee in het uitbreidingsjaar. Zonder voorbereiding komt daar de bronmeerprijs bij. Een ingevuld totaal bij **Meerkosten uitbreiding** vervangt alle posten in het uitbreidingsjaar, ook bij € 0. De afzonderlijke voorbereiding bij start blijft staan.

### Lucht-water en PVT vanaf beta.10

Voor lucht-water gebruiken we het midden van de woningraming in [PBL, Startanalyse 2025, tabel 21](https://www.pbl.nl/downloads/pbl-2025-concept-verdiepend-rapport-startanalyse-2025-5630pdf). De vaste kosten liggen tussen € 4.562 en € 6.843 en de variabele tussen € 430 en € 644 per kW. De prijs inclusief btw op prijspeil 2025 is (5.702,50 + 537 × kW) × 1,033² × 1,21, afgerond op hele euro’s. De inflatiecorrectie is dezelfde als bij bodem. De oude ketel verwijderen zit in de raming. Daarom vervalt de standaardtoeslag voor overig werk bij lucht-water. De € 12.000 voor 8 kW van Milieu Centraal blijft een vergelijkingswaarde.

We rekenen met minimaal de huidige vermogensschatting. Een zwaardere opgegeven buitenunit verhoogt het basisbudget. Alleen het positieve verschil tussen de modelprijzen voor toekomstig en beschikbaar vermogen telt als automatische uitbreiding, inclusief eventuele groepskorting. Een verschil van 4 naar 5 kW geeft € 10.830 min € 10.136, dus € 694 vóór korting. Een daadwerkelijke vervanging kan duurder zijn. Gebruik dan de offerte.

[Milieu Centraal over PVT](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/welke-warmtepompen-zijn-er/#volledig-elektrisch-met-pvt-panelen) noemt voor een goed geïsoleerde woning circa 10–20 panelen op 18–36 m², afhankelijk van merk en type. We combineren het midden van dat bereik als rekenaanname met het afzonderlijke [prijsvoorbeeld van € 35.000 voor 6 kW](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/). De verhouding van 2,5 panelen per kW is een eigen aanname. Het aantal wordt naar boven afgerond. We rekenen met 1,8 m² per paneel, € 16.000 voor installatie en € 19.000 voor 15 panelen inclusief montage. Deze verdeling is indicatief. De aparte voorbeeldpost van € 1.000 voor overig werk blijft instelbaar.

Bij PVT telt het verschil tussen de afgeronde paneelkosten mee, plus de ingevoerde pompaanpassing. Een grotere pomp garandeert geen voldoende grote bron. De dakcontrole vergelijkt het benodigde paneeloppervlak met de ingevulde bruikbare ruimte. Zonder ingevuld oppervlak volgt geen geschiktheidsoordeel. Elektrische opbrengst wordt apart ingevoerd en verandert niet automatisch met het paneelaantal.

Een handmatig totaal bij Meerkosten uitbreiding vervangt de losse uitbreidingsposten. Jaar 1 telt mee bij start, latere jaren met inflatie in het gekozen jaar. Vermogenswaarschuwingen wijzigen de ISDE of het rendement niet. Laat het ontwerp door een installateur controleren.

## Isolatieadvies vanaf beta.11

Bij woninglabel D, E, F of G toont de calculator een advies om eerst de isolatie, ventilatie en geschiktheid voor lage temperaturen te beoordelen. Deze lettergrens is een eigen signaleringskeuze. [Milieu Centraal](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/) adviseert voor een volledig elektrische warmtepomp een redelijk tot goed geïsoleerde woning. Het energielabel alleen kan die geschiktheid niet vaststellen. Het advies blokkeert de berekening niet en veronderstelt geen isolatiekosten of besparingen.

Bij identieke bronprofielen kan de uitkomst gelijk blijven. Label C en onbekend gebruiken beide de neutrale correctiefactor 1. De schatting betreft de bestaande woning. Een uitbreiding behoudt haar eigen warmtevraag per m².

## Passieve basis en actieve pieken vanaf beta.12

Bij gecombineerde bodemkoeling verdeelt de gebruiker de jaarlijkse koudebehoefte over beide koelwijzen. De verdeling is een scenario. De calculator voorspelt geen piekmomenten, draaiuren of broncapaciteit. Het instelbare voorbeeld gebruikt 80% passief, met een rendement van 12 voor passief en 4 voor actief. Beide rendementen omvatten de bijbehorende pompen. De verdeling en rendementen zijn rekenaannames. Controleer het ontwerp en de productgegevens.

Bij 1.200 kWh koude per jaar vraagt het passieve deel 960 / 12 = 80 kWh stroom. Het actieve deel vraagt 240 / 4 = 60 kWh. De totale koelstroom van de warmtepomp is dan 140 kWh. De twee regels onder het totaal zijn een uitsplitsing. Eventuele ventilatorstroom van fancoils komt er één keer bij.

Een handmatig ingevoerd totaal voor koelstroom, inclusief een expliciete nul, heeft voorrang. We verdelen dat naar rato van het passieve aandeel gedeeld door het passieve rendement en het actieve aandeel gedeeld door het actieve rendement. De calculator gebruikt de gezamenlijke stroomvraag voor de kosten met zonnepanelen, batterij en EMS. Vermeden airco, koelmodule, onderhoud en vervanging worden per installatie geteld. Het losse SEER-veld blijft bewaard voor de afzonderlijke koelwijzen.

## Bijkomende kosten van fancoils vanaf beta.13

De automatische raming geldt voor lucht-water, bodem en PVT. Zonder eigen aantal gebruiken we één fancoil per gekoelde kamer. Voor nieuwe fancoils komt er één keer € 500 per woning bij voor regeling en condensbeveiliging. Voor drie toestellen wordt de investering 3 × (€ 1.000 + € 375) + € 500 = € 4.625. Bij bestaande fancoils veronderstellen we dat de regeling aanwezig is. Er is dan geen automatische aanschaf of vervanging. Een offerte kan de extra kosten en vervanging alsnog invullen.

Voor nieuwe en bestaande toestellen gebruiken we € 25 per jaar per fancoil als onderhoudsreserve en 15 kWh per jaar per fancoil voor ventilatie. De [Daikin Altherma HPC-catalogus, elektrische specificaties FWXV-ATV3(R)](https://www.daikin.eu/content/dam/document-library/catalogues/heat/heat-emitters/fwxv-atv3/Daikin%20Altherma%20HPC_Product%20catalogue_ECPEN20-793A_English.pdf) vermeldt voor drie toestellen een maximaal elektrisch vermogen van 19, 20 en 29 W. We gebruiken 20 W als voorbeeld en nemen 750 equivalente vollasturen voor koelen aan. Dat geeft 20 × 750 / 1.000 = 15 kWh. Stand-by en gebruik voor verwarming zijn buiten deze extra koelpost gehouden.

De draaiuren en bedragen voor montage, leidingen, regeling en onderhoud zijn zelfgekozen scenarioaannames. Er is geen landelijk tarief vastgesteld. Een koelmodule kan inbegrepen zijn. Zonder offerte is de meerprijs onbekend en telt deze als nul. Het scherm vermeldt welke voorziening bij de gekozen techniek gecontroleerd moet worden. Gecombineerde koeling telt de apparatuur, ventilatoren en onderhoud eenmaal. Het werkelijke aantal draaiuren kan per koelwijze verschillen. Pas zo nodig de jaartotalen aan.

Bij herstel van oudere instellingen worden alleen opgeslagen standaardnullen met herkomst ‘start’ omgezet naar automatische ramingen. Eigen waarden inclusief nul blijven behouden.
