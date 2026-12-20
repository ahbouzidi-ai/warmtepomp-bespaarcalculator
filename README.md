# warmtepomp-bespaarcalculator
Onafhankelijke landelijke calculator voor de financiële vergelijking van verwarmings- en koeltechnieken

## 3.0-beta.8 · ter beoordeling

Start in deze map met `python -m http.server 8000 --bind 127.0.0.1` en open http://127.0.0.1:8000/. Er is geen bouwstap. [Open de liveversie 3.0-beta.5](https://ahbouzidi-ai.github.io/warmtepomp-bespaarcalculator/).

1. Kies warmtenet, aardgas of elektrische verwarming. Het optionele Pascalkwartier-profiel biedt eigen tarieven en een lokale schattingsregel. Wisselen bewaart uw verbruik.
2. Open **Uw woning en tarieven**. Vul uw jaarverbruik inclusief tapwater in of gebruik de schatknop. Woningtype en label zijn facultatief.
3. Kies een of meer systemen. Kies bij Koeling uw situatie. Laat de koelbehoefte leeg voor de automatische schatting. De calculator berekent het netto voordeel. Pas in uitgebreide modus per systeem het rendement, eigen waarden en een eventueel vervallen aankoopbedrag aan.
4. Vergelijk de resultaten en scenario’s. Controleer tarieven, installatieofferte en meldcode voordat u beslissingen neemt.

Zie [wijzigingen](CHANGELOG.md), [methodiek en bronverantwoording](METHODOLOGIE.md), [privacy](PRIVACY.md), [disclaimer](DISCLAIMER.md) en [testverslag](TESTS.md).

De Umami-koppeling verwacht het landelijke GitHub Pages-pad. Controleer bij een ander domein vóór ingebruikname de productiecontrole in index.html. Gebruik het pad voor paginaweergaven en het voorvoegsel `landelijk_` voor gebeurtenissen.

Bekijk het [fictieve voorbeeldrapport](Voorbeeldrapport.pdf) en de [praktijktoets](VALIDATIE.md). De openbare bèta staat op main. De praktijktoets met individuele jaarafrekeningen en offertes staat nog open.

### Koeling en afgiftesysteem

Kies in onderdeel 1 een koelsituatie en het aantal kamers. Open in onderdeel 2 elke gewenste techniek en kies vloer, bestaande fancoils of nieuwe fancoils (koelconvectoren). Laat de installateur de capaciteit per kamer en eventuele ontvochtiging beoordelen. Controleer welke posten in de basisofferte zitten en voer alleen meerkosten in. De extra investering en het verschil ten opzichte van de eerste geselecteerde techniek staan in onderdeel 3.

Het [voorbeeldrapport met vier kamers](Voorbeeldrapport.pdf) toont een fictieve vergelijking. Bij publicatie van Beta.6 moeten de documentatielinks in index.html terug naar main.

### Bodemwarmtepomp

Kies laag, midden of hoog. Het vermogen volgt de ruimtewarmte van de huidige woning of uw eigen invoer. Vul voor een eigen bron de offerte inclusief btw per onderdeel in. Bij één totaalprijs vult u die bij installatie in en € 0 bij bron. Laat beide velden leeg voor de automatische raming. Ook eerder opgeslagen bedragen blijven gelden totdat u ze wist.

Voor een gedeelde bron vult u de totale bronprijs voor het project in en controleert u het aantal aangesloten woningen. De calculator verdeelt dat bedrag gelijk over de woningen.

### Uitbreiding plannen

Vul bij **Toekomstige uitbreiding** alleen het extra oppervlak in. Kies jaar 1 als de woning bij installatie al groter is. Vanaf jaar 2 kunt u bij de bodemwarmtepomp kiezen tussen **Later aanpassen** en **Nu al voorbereiden**. De laatste optie rekent de ruimere bron direct mee. Vul in de uitgebreide modus bij **Levensduur en vervanging** onder **Meerkosten uitbreiding** het bedrag in dat u in het uitbreidingsjaar nog moet betalen, uitgedrukt in prijzen van nu. Vul 0 in voor kosten die al in een offerte zitten.
