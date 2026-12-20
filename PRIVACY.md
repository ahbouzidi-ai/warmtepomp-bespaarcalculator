# Privacy en controleerbaarheid

Versie 20 december 2026.

De calculator vraagt geen naam, adres, klantnummer, account of jaarafrekening. Invoer en berekeningen worden in de browser verwerkt. De huidige applicatiecode bevat geen functie voor het verzenden van ingevulde energiegegevens naar een server en geen centrale database voor rekengegevens.

## Lokale opslag

Bij lokaal opslaan worden ook de uitbreidingsplanning, pompgegevens, dakoppervlak, paneelgegevens en eventuele boorprijzen in de browser bewaard. Deze waarden gaan niet mee in de statistieken.
Met Bewaar instellingen worden invoerwaarden en herkomstlabels opgeslagen in localStorage van de browser. Herstel instellingen leest die gegevens terug. Op een gedeeld apparaat kunnen anderen met hetzelfde browserprofiel deze gegevens mogelijk terugzien. Verwijder de sitegegevens via de browserinstellingen om ze te wissen. Een afgedrukt of als PDF opgeslagen rapport blijft onder uw eigen beheer.

## Bezoekstatistieken (Umami)
Op het beoogde productieadres gebruiken we Umami Cloud voor bezoekstatistieken zonder trackingcookies. Het script wordt uitsluitend geladen op https://ahbouzidi-ai.github.io/warmtepomp-bespaarcalculator/ of index.html daaronder, bij openen zonder queryparameters of fragment. Lokaal en in ontwikkelpreviews blijft het uit. De landelijke versie gebruikt dezelfde Umami-website-ID als de wijkcalculator. Filter paginaweergaven op het landelijke pad en gebeurtenissen op het voorvoegsel landelijk_. De statistieken staan in hetzelfde dashboard. De statistieken omvatten paginaweergaven, technische bezoekgegevens (zoals browser, apparaat, verwijzende pagina en indicatieve locatie), en vaste gebeurtenisnamen voor eerste invoerwijziging, eerste geldig berekend resultaat, moduskeuze, warmtepomptype en openen van het printvenster. Geen ingevulde rekenwaarden worden meegestuurd. Umami verwerkt technische netwerkgegevens; zie https://umami.is/privacy. De gebeurtenissen worden alleen voor gebruiksstatistieken gebruikt. Een geldig resultaat betekent niet dat alle velden handmatig zijn ingevuld. Blokkering van het script kan metingen verhinderen.

## Hosting en externe links
GitHub Pages levert de website en het lokale JavaScript-bestand. GitHub kan daarbij technische bezoekersgegevens verwerken, waaronder IP-adressen. Zie [GitHub privacyverklaring](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). Externe bronlinks openen websites met eigen privacyvoorwaarden.

## Zelf controleren
Bekijk index.html en isde.js in de openbare repository. Open de ontwikkelaarstools van de browser (F12), kies Network, herlaad de pagina en wis de lijst met verzoeken. Wijzig daarna invoerwaarden, selecteer een warmtepomp en bekijk de resultaten. Er kunnen verzoeken naar Umami ontstaan met vaste gebeurtenisnamen en technische bezoekgegevens, maar niet met ingevulde rekenwaarden. Controleer de request payload. Onder Application / Local Storage kunt u de lokale opslag controleren.

Dit is een beschrijving van de huidige code, geen onafhankelijke beveiligingsaudit of garantie tegen toekomstige wijzigingen, browserextensies of kwetsbaarheden.

De bèta verwerkt het aantal bewoners en kamers, de cv-ketelgegevens en de herkomst van kernvelden lokaal. Het rapport bevat een overzicht van de invoer. Controleer dit voordat u het met anderen deelt. Voor de openbare tests en het voorbeeldrapport zijn geen persoonlijke afrekeningen gebruikt.

De koelverdeling, rendementen en kosten voor koelafgifte blijven bij de andere invoer in uw browser en kunnen zichtbaar zijn in het door u gemaakte rapport.
