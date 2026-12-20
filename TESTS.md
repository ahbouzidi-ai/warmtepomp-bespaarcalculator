# Testverslag 3.0-alpha.6

Op 19 december 2026 uitgevoerd op Linux met Chromium 156.0.8078.79. Start vanuit de projectmap met `python tests/check.py`. Vereist Python met Playwright, Chromium en pdftotext op het zoekpad. De test start zelf een tijdelijke lokale server.

| Onderdeel | Uitkomst |
| --- | --- |
| Rekenen en bediening | 110 controles geslaagd, inclusief drie referenties × drie technieken × drie scenario’s, kasstromen versus totale kosten, financiering met restschuld, uitbreiding, opslag, profielen, schatting, PV, batterij, subsidie en koeling |
| Rekenankers | 1.040 m³ tegen € 1,37 plus € 360 geeft € 1.784,80. Bij 5.000 kWh en factor 2 volgt 36 GJ en € 1.050. RVO-voorbeeld 2027 voor 4 kW A+++ met slimme aansturing geeft € 1.955 |
| Schermen | Geen horizontale pagina-overloop bij 320, 390, 768 en 1440 pixels. Schermafbeeldingen van start en resultaten worden in de tijdelijke map geschreven. Mobiel en desktop visueel bekeken tijdens ontwikkeling |
| PDF | Vanuit gesloten panelen bevat de PDF de gekozen verwarming en netto investering. Na afdrukken zijn de panelen weer gesloten |
| Statistieken | Lokaal geen tracker. Gesimuleerd productiepad met onderschepte verzoeken gaf vier landelijke gebeurtenissen met elk alleen een vaste naam. Geen live statistieken verstuurd |
| JavaScript | Geen ongehanteerde paginafouten tijdens de test |

De controles dekken niet alle combinaties. Firefox, Safari, fysieke telefoons, daadwerkelijke Umami-ontvangst en de juridische of installatietechnische juistheid zijn niet onafhankelijk getest. De woningfactoren zijn niet gekalibreerd op gemeten verbruik.

## Alpha.7

126 controles geslaagd in Chromium 156, inclusief 16 nieuwe controles voor koeling met en zonder airco, drie rendementen, eigen waarden, validatie, stroomtarief, PV en terugkeer naar de oorspronkelijke NCW. Ook de vier schermbreedtes, PDF en gesimuleerde statistieken zijn opnieuw getest.

## Alpha.8

Op 19 december 2026 slaagden 152 controles in Chromium 156. De nieuwe gevallen omvatten vier situaties, woningschatting, 2 kWh invoer, afronding, levensduur, vervangingen, financiering en herstel uit alpha.7. De test controleert ook PDF, statistieken en pagina-overloop bij 320, 390, 768 en 1440 pixels. De mobiele koelsectie is visueel bekeken. Er is geen onafhankelijke validatie van de woningschatting.

## 3.0-beta.5 · 19 december 2026

Chromium 156.0.8078.79, Firefox 153.0 en WebKit 26.5 op Linux slaagden elk voor dezelfde 169 controles, acht publieke kostenvoorbeelden en tien financiële schema’s. Zie [validatie](VALIDATIE.md). De tests gebruiken 320, 390, 768 en 1440 pixels. De mobiele samenvatting en de vijf pagina’s van het fictieve voorbeeld zijn visueel gecontroleerd. De PDF-test draait alleen in Chromium. WebKit op Linux is geen test op een fysieke iPhone. Umami is gesimuleerd.

Gebruik Python met Playwright, Chromium op het zoekpad, pdftotext en de bijpassende Playwright-browsers met hun systeembibliotheken.

```sh
python tests/check.py
ENGINE=firefox python tests/check.py
ENGINE=webkit python tests/check.py
python tests/example.py
```

De laatste opdracht vernieuwt Voorbeeldrapport.pdf. Elke testrun gebruikt een lokale server. Browserprofielen voor de openbare rekenvoorbeelden en de bediening zijn gescheiden omdat Firefox formulierwaarden kan behouden bij herladen.

## 3.0-beta.6 · 19 december 2026

Chromium 156.0.8078.79, Firefox 153.0 en WebKit 26.5 doorliepen elk 202 reken- en functiecontroles plus de acht openbare vergelijkingen en tien kasstroomschema’s. Nieuwe controles betreffen onder meer financiering, afgiftekosten, ventilatorstroom, vervanging, nulwaarden, onvoldoende comfort, de drie technieken en herstel van oudere invoer. Layout getest bij 320, 390, 768 en 1440 pixels. De mobiele en brede weergave en het vijf pagina’s tellende fictieve PDF-voorbeeld zijn visueel gecontroleerd.

Het rekenvoorbeeld geeft voor vier fancoils 4 × (€ 1.000 + € 375) + € 500 = € 6.000. Een bestaande vloer met € 500 regeling en € 1.000 module kost in dit voorbeeld € 1.500 extra. Het verschil is € 4.500. Een aparte controle vergelijkt het nominale koelvoordeel met het verschil in cumulatieve kasstromen zonder lening tussen koelen en niet koelen. Dit zijn fictieve kosten en geen bewijs van technisch gelijkwaardige prestaties.

## 3.0-beta.7 · 20 december 2026

Lokaal geslaagd in Chromium 156, Firefox 153 en WebKit 26.5 met per browser 228 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. Onder meer prijsvarianten, eigen invoer, opgeslagen bedragen, gedeelde bron, rapport en gesimuleerde Umami-gebeurtenissen getest. Schermafbeeldingen gemaakt bij 320, 390, 768 en 1440 pixels. Prijsblok visueel beoordeeld in Chromium bij 320 en 1440 pixels. Voorbeeldrapport opnieuw gegenereerd. Geen markttoets met echte offertes.

## 3.0-beta.8 · 20 december 2026

Chromium 156 en WebKit 26.5 doorliepen elk 242 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. Het testprofiel met warmtenet gebruikt 30 GJ inclusief 8 GJ tapwater, 40 m² extra en 35 kWh/m² per jaar. Afkoppeling staat voor deze prijsvergelijking op nul.

- Direct uitbreiden geeft 5 kW en € 22.360 in het middenscenario.
- Bij aanpassing in jaar 4 blijft de startprijs € 20.630. De kasstroom bevat pas in jaar 4 de € 1.730 meerprijs met drie jaar inflatie.
- Voorbereiding verhoogt de investering direct met € 1.730. De latere automatische toeslag vervalt. Eigen bedragen bij start en bij uitbreiding, expliciet nul en verwijderen van de uitbreiding zijn gecontroleerd.
- Schermbreedtes 320, 390, 768 en 1440 pixels getest. Het prijsblok is visueel gecontroleerd in Chromium op 320 en WebKit op 1440 pixels. De rapporttest volgt het warmtenetprofiel en controleert de afzonderlijke post voor de ruimere bron.

## 3.0-beta.9

Chromium 156 en WebKit 26.5 doorliepen elk 258 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. De bediening is ook getest door 40 m² in te vullen en op **Ik breid later uit** te klikken. Jaar 2 verschijnt en het oppervlak blijft behouden. De eenvoudige modus telt € 22.360 bij start voor het referentievoorbeeld. Herstellen van een opgeslagen uitbreiding in jaar 4 activeert de uitgebreide modus.

Bij 15 extra boormeters à € 80 en € 500 pompaanpassing controleert de test € 1.200 bij voorbereiding en € 500 later, of € 1.700 samen bij uitstel. Ook negatieve waarden, de vermogenswaarschuwing en een vervangend offertebedrag zijn getest. De eenvoudige invoer op 320 pixels en uitgebreide prijsweergave op 1440 pixels zijn visueel beoordeeld.

## 3.0-beta.10

Chromium 156 en WebKit 26.5 doorliepen elk 284 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. De nieuwe velden zijn getest bij 320, 390, 768 en 1440 pixels. De twee nieuwe invoergroepen zijn in Chromium visueel beoordeeld bij 320 en 1440 pixels. Het voorbeeldrapport is opnieuw gegenereerd en gecontroleerd op de vermogens- en paneelgegevens.

Het voorbeeld van 4 naar 5 kW geeft automatisch € 694 extra voor lucht-water en € 3.800 voor drie extra PVT-panelen. Een opgegeven buitenunit van 6 kW voorkomt de automatische uitbreidingspost. Voor 13 panelen van 1,8 m² verschijnt een waarschuwing bij 23 m² bruikbaar dak en niet bij 23,4 m². Ook minimumvermogen, afwijkende paneelprijzen, offertes, uitstel en lokaal herstel zijn getest. Dit zijn modelcontroles zonder technische validatie van een specifieke woning.

## 3.0-beta.11

In Chromium en WebKit zijn de 284 reken- en functiecontroles en 10 kasstroomschema’s aangevuld met bedieningstests voor de woninggegevens. Zonder schatknop levert 120 m² bij de landelijke startwaarden 27,94 GJ per jaar op, een appartement 23,95 GJ en daarna label D 26,34 GJ. De test controleert het advies bij D, E, F en G en het verdwijnen bij C en onbekend.

Na handmatige invoer blijft 25 GJ behouden terwijl de indicatie wijzigt. De schatknop neemt de actuele waarde weer over. Ook voor gas en elektrische verwarming zijn automatische aanpassing en behoud van handmatige invoer getest. Het advies is visueel gecontroleerd op 320 en 1440 pixels. Na verbreding van de woninggroep is de gerichte bedieningstest in Chromium herhaald.

## 3.0-beta.12

Chromium en WebKit doorliepen elk 306 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. Bij 1.200 kWh koude, 80% passief, rendementen 12 en 4 en € 0,21/kWh geeft het model 80 + 60 kWh stroom en € 29,40 kosten. Met 10 kWh ventilatorstroom wordt dit € 31,50. De grensgevallen 0% en 100% geven 300 respectievelijk 100 kWh. Getest zijn ook ongeldige aandelen en rendementen, eigen stroomtotalen inclusief nul, wisselen van koeltechniek, uitschakelen van koeling, opslaan en herstellen.

De schermcontroles gebruiken breedtes van 320, 390, 768 en 1440 pixels. De Chromium-rapporttest controleert beide deelposten. Het fictieve voorbeeldrapport combineert bodemkoeling met nieuwe fancoils. De korte keuzetekst **Passief + actief** voorkomt afkapping op smalle schermen.

## 3.0-beta.13

Chromium en WebKit doorliepen elk 360 reken- en functiecontroles en 10 onafhankelijke kasstroomschema’s. Voor lucht-water, bodem en PVT geven drie nieuwe fancoils een investering van € 4.625 exclusief module, € 3.000 vervanging, 45 kWh extra per jaar en € 75 extra onderhoud per jaar. Getest zijn ook wijziging van aantallen, bestaande convectoren, terugschakelen naar vloerkoeling, expliciete nullen, herstel van oude standaardnullen en een handmatige moduleprijs bij gecombineerde koeling.

Bij de eerste Chromium-test behield een eerdere test een expliciete nul voor de ventilatorstroom. De test maakt dat veld nu leeg voordat de automatische schatting wordt gecontroleerd. De bediening is gecontroleerd bij 320, 390, 768 en 1440 pixels. De mobiele velden voor de drie nieuwe toestellen zijn visueel gecontroleerd in WebKit. Het fictieve rapport toont € 4.625 zonder extra module en € 5.625 met € 1.000 modulekosten. De tests valideren de formules, niet de hoogte van de prijsvoorbeelden.

## 3.0-beta.14

Met Chromium controleert tests/example.py de overeenkomst tussen de zichtbare kop, de paginatitel en de Open Graph-titel, plus de beschrijving en de paginabreedte bij 320, 390, 768 en 1440 pixels. Het script maakt schermafbeeldingen en genereert het fictieve voorbeeldrapport. De presentatie op externe deelplatforms is niet getest.
