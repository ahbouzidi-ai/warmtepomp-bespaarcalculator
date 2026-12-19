# Validatie landelijke bèta

Op 19 december 2026 vergeleken met [Milieu Centraal, volledige warmtepomp](https://www.milieucentraal.nl/energie-besparen/duurzaam-verwarmen-en-koelen/volledige-warmtepomp/). Elk voorbeeld betreft twee personen. De bron rondt af op tientallen euro’s.

| Woning | Isolatie | m³ gas | kWh ketel | kWh warmtepomp | Bronbesparing | Berekend |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Tussen | Redelijk | 1020 | 260 | 3560 | € 1060 | € 1064,40 |
| Tussen | Goed | 770 | 220 | 2970 | € 840 | € 837,40 |
| Hoek | Redelijk | 1230 | 290 | 4070 | € 1250 | € 1251,30 |
| Hoek | Goed | 950 | 250 | 3410 | € 1000 | € 997,90 |
| Twee-onder-een-kap | Redelijk | 1390 | 390 | 4440 | € 1410 | € 1413,80 |
| Twee-onder-een-kap | Goed | 1070 | 270 | 3680 | € 1110 | € 1109,80 |
| Vrijstaand | Redelijk | 1930 | 400 | 5670 | € 1900 | € 1897,40 |
| Vrijstaand | Goed | 1460 | 330 | 4540 | € 1480 | € 1476,10 |

De onafhankelijke formule in [benchmarks.py](tests/benchmarks.py) is 1,37 × m³ gas + 360 + 0,21 × (kWh ketel − kWh warmtepomp). Zowel het gasverbruik als het stroomverbruik komt uit de bron. De test kiest het rendement dat bij het gepubliceerde verbruik hoort. Hiermee toetsen we de kostensom. Een afwijking tot € 4,40 zegt niets over de nauwkeurigheid van de voorspelde warmtevraag of het rendement bij een individuele woning.

Daarnaast berekent Python tien kasstroomschema’s met een ketel van € 2.000, aanschaf bij aanvang of na 1, 3, 5 of 8 jaar, en 0% of 4% rente. De lening is 60% van € 10.000. De termijn volgt uit de contante waarde van alle 120 betalingen. De restschuld na vijf jaar is de contante waarde van de resterende 60 termijnen. Jaarstanden en beide netto contante waarden zijn vergeleken met het JavaScript-model.

## Openstaande praktijktoets

Er waren geen individuele jaarafrekeningen en bijbehorende offertes in het landelijke project. Het [voorbeeldrapport](Voorbeeldrapport.pdf) is fictief. Een externe audit en gebruikerstest met bewoners hebben nog niet plaatsgevonden.

Voor controle met echte gegevens volstaan de volgende geanonimiseerde waarden. Houd documenten met namen, adressen, klantnummers en meternummers buiten de openbare repository.

1. Noteer verwarmingsvorm, oppervlak, bouwperiode, bewoners, jaarverbruik en eventueel tapwater over dezelfde twaalf maanden. Vergelijk de woningschatting vóór het invoeren van gemeten verbruik.
2. Splits de nota in verbruik, vaste bedragen, contractwijzigingen en eenmalige posten. Vergelijk de herberekende kosten met dezelfde posten op de nota.
3. Splits de offerte in installatie, bron, meerwerk, onderhoud, meldcode en btw. Controleer of collectieve kosten per woning staan en voorkom dubbeltelling.
4. Vergelijk waar beschikbaar een volledig jaar na installatie. Leg afwijkingen door weer, uitbreiding, andere instellingen of extra koeling afzonderlijk vast.
5. Registreer alleen geaggregeerde bevindingen en voeg bij rekenfouten een fictieve regressietest toe.
