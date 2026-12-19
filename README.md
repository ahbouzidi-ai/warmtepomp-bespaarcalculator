# warmtepomp-bespaarcalculator
Onafhankelijke landelijke calculator voor de financiële vergelijking van verwarmings- en koeltechnieken

## 3.0-beta.5 · ter beoordeling

Start in deze map met `python -m http.server 8000 --bind 127.0.0.1` en open http://127.0.0.1:8000/. Er is geen bouwstap. [Open de liveversie alpha.8](https://ahbouzidi-ai.github.io/warmtepomp-bespaarcalculator/).

1. Kies warmtenet, aardgas of elektrische verwarming. Het optionele Pascalkwartier-profiel biedt eigen tarieven en een lokale schattingsregel. Wisselen bewaart uw verbruik.
2. Open **Uw woning en tarieven**. Vul uw jaarverbruik inclusief tapwater in of gebruik de schatknop. Woningtype en label zijn facultatief.
3. Kies een of meer systemen. Kies bij Koeling uw situatie. Laat de koelbehoefte leeg voor de automatische schatting. De calculator berekent het netto voordeel. Pas in uitgebreide modus per systeem het rendement, eigen waarden en een eventueel vervallen aankoopbedrag aan.
4. Vergelijk de resultaten en scenario’s. Controleer tarieven, installatieofferte en meldcode voordat u beslissingen neemt.

Zie [wijzigingen](CHANGELOG.md), [methodiek en bronverantwoording](METHODOLOGIE.md), [privacy](PRIVACY.md), [disclaimer](DISCLAIMER.md) en [testverslag](TESTS.md).

De Umami-koppeling verwacht het landelijke GitHub Pages-pad. Controleer bij een ander domein vóór ingebruikname de productiecontrole in index.html. Gebruik het pad voor paginaweergaven en het voorvoegsel `landelijk_` voor gebeurtenissen.

Bekijk het [fictieve voorbeeldrapport](Voorbeeldrapport.pdf) en de [praktijktoets](VALIDATIE.md). De testversie staat op ontwikkeling/beta. Publicatie vereist afzonderlijk akkoord. De bestaande versielijn is 3.0. De mijlpaal voor de eerste stabiele landelijke uitgave wordt aangeduid als 1.0 in de roadmap.

Voor vrijgave moeten de praktijktoets en actuele tarieven, meldcodes en subsidievoorwaarden worden beoordeeld. Controleer ook de definitieve versieaanduiding en zet de documentatielinks in index.html bij publicatie terug naar main. Test de goedgekeurde versie opnieuw en vergelijk de openbare bestanden na het bouwen met de geteste versie.
