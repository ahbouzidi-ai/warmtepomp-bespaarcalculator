# De onafhankelijke Warmtepomp Bespaarcalculator

Vergelijk lucht-water-, bodem- en PVT-warmtepompen voor uw woning. Bekijk wat verwarmen en koelen u per jaar kunnen kosten als u overstapt van een warmtenet, aardgas of elektrische verwarming. Neem ook subsidie, financiering, onderhoud en een toekomstige uitbouw mee.

Dit landelijke bewonersinitiatief heeft geen commercieel oogmerk. U kunt zonder registratie rekenen met uw eigen tarieven en offertes. De [rekenmethode en bronnen](METHODOLOGIE.md) zijn openbaar.

## 3.0-beta.14 · ter beoordeling

Start in deze map met `python -m http.server 8000 --bind 127.0.0.1` en open http://127.0.0.1:8000/. Er is geen bouwstap. [Open de liveversie 3.0-beta.13](https://ahbouzidi-ai.github.io/warmtepomp-bespaarcalculator/).

1. Kies warmtenet, aardgas of elektrische verwarming. Het optionele Pascalkwartier-profiel biedt eigen tarieven en een lokale schattingsregel. Wisselen bewaart uw verbruik.
2. Open **Uw woning en tarieven**. Vul uw huidige oppervlak in. Woningtype en energielabel zijn optioneel en werken de schatting direct bij. Een zelf ingevuld jaarverbruik inclusief tapwater blijft leidend tot u **Gebruik deze schatting** kiest.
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

Vul bij **Toekomstige uitbreiding** de extra m² in. In de eenvoudige modus telt de grotere woning meteen mee in de begroting en vanaf jaar 1 in het verbruik.

Klik voor uitstel op **Ik breid later uit**. De uitgebreide modus opent met jaar 2 of het eerder gekozen jaar. Pas het jaar aan en kies bij de bodemwarmtepomp of u de bron alvast voorbereidt. Daar kunt u ook het vermogen, de extra boormeters, de prijs per meter en de kosten van een pompaanpassing invullen.

Terug naar eenvoudig rekent weer met jaar 1. Bij lokaal opslaan in die modus bewaart u jaar 1. Een opgeslagen latere uitbreiding opent in de uitgebreide modus.

### Lucht-water en PVT

De eenvoudige modus berekent de investering automatisch. In de uitgebreide modus kunt u per techniek de regeling, het beschikbare thermische vermogen en bij een modulerende pomp het minimum invoeren. Bij uitbreiding kunt u een prijs voor aanpassing of vervanging opgeven. Bij PVT kunt u ook het ontwerp en de bruikbare dakruimte controleren.

Ingevulde basisprijzen, ook uit eerdere versies, hebben voorrang. Maak de prijsvelden leeg voor de automatische raming. Vul bij **Meerkosten uitbreiding** het totaal van de extra werkzaamheden in of € 0 als ze al bij de basisprijs horen.

### Gecombineerde bodemkoeling

Kies bij **Koeling** een situatie met koelvraag. Open bij de bodemwarmtepomp **Koeling en afgiftesysteem** en kies bij **Koeltechniek** de optie **Passief + actief**. Kies uw afgiftesysteem, bijvoorbeeld nieuwe fancoils. Pas het passieve aandeel van de jaarlijkse koelvraag en beide rendementen aan. Voer de meerprijs voor de twee koelvoorzieningen samen één keer in. Ventilatorstroom voor alle kamers staat apart.

De resultaten tonen de stroom voor basiskoeling en piekkoeling afzonderlijk. De standaardkeuze voor bodem blijft passief. Laat controleren of uw toestel en bron ook actieve koeling ondersteunen.

### Nieuwe of bestaande fancoils

Kies bij **Koeling en afgiftesysteem** de aanwezige of nieuwe fancoils. Het aantal volgt het aantal te koelen kamers, tenzij u zelf een aantal invult. Bij drie nieuwe toestellen raamt de calculator € 4.625 bij aanschaf, 45 kWh extra per jaar en € 75 extra onderhoud per jaar. Bij bestaande fancoils blijven alleen de ramingen voor stroom en onderhoud over.

Bedragen voor regeling, onderhoud, ventilatorstroom en vervanging zijn totalen voor alle kamers. Vul 0 in voor een post die al in een andere prijs of het stroomverbruik zit. Maak het veld leeg om de raming te herstellen. Vraag de meerprijs voor de koelmodule op. Tot u die invoert, is er geen bedrag voor opgenomen.
