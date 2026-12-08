# Richtlijnen Wrapp social posts

Eén bron voor de geplande taak en het Claude project "WRAPP social media".

## Kanalen
- Facebook pagina WRAPP (page id 1020533191152855), Instagram wrapp.official (IG user id 29468058659510080), gepost via Composio.
- Elke 2 dagen een post, rond 10:00 Europe/Amsterdam.

## Inhoud
- Doelgroep: wrappers. Toon: jong, speels, simpel, snel en waardevol. Geen detective of mystery sfeer.
- Hoofdonderwerp: live opdrachten met open plekken. Klantnaam mag genoemd worden, nooit taggen (geen @). BV of NV weglaten (Peppernuts, niet Peppernuts BV).
- Niet gebruiken: interne audit opdrachten en opdrachten met beperkte zichtbaarheid.
- Een wrapper krijgt zijn uitgaven vergoed tot een maximum ("tot maximaal €17,50"), nooit "verdient".
- Alleen feiten uit de database (bedrijf, plaatsen, bedrag, einddatum). Niets verzinnen.
- Merknaam in lopende tekst: Wrapp. Nederlands. Nergens verbindingsstreepjes of gedachtestreepjes.
- Facebook caption eindigt met https://wrapp.app.link/dRexBrRlE3b. Instagram caption: "Link in bio". Maximaal 3 hashtags.

## Opmaak
- Huisstijl: DM Sans, geel #FEFA8B, navy #170556, paars #8F7FF9, mint #B7FCBF, lichtblauw #C3E5EE, logo links boven.
- Generator: `python3 tools/render.py post.json uitmap`. 4 slides = carrousel, 1 slide = losse post (optioneel "theme" 0 tot 3).
- Koppen max 60 tekens, regels max 100 tekens. Controleer elke slide visueel.

## Variatie (roteren, in deze volgorde)
1. Carrousel van 4 slides over een live opdracht.
2. Losse post (1 slide) met een korte oproep ("Nog X plekken in <stad>").
3. Foto met tekst: door AI gemaakte sfeerfoto met kop en regel erop (tools/photo_overlay.py). Fotoprompt: alleen een veilige scène zonder gezichten of handen in beeld (bijvoorbeeld een tafel met koffie en iets lekkers en een telefoon, of mensen van achteren of op afstand), warm daglicht, geen tekst, geen logo's, geen leesbare letters, onderste helft rustig voor de tekst.
4. Video: dezelfde 4 slides van een carrousel als korte video (tools/video.py, 12,5 seconde, schuifovergangen). Op Instagram als Reel, op Facebook als video.
5. Carrousel "zo werkt Wrapp" (kiezen, bezoeken, vragenlijst, vergoeding), alleen met feiten die kloppen.
Wissel af in kleur (thema), stad en zaak. Herhaal geen opdracht uit de laatste 5 posts.

## Repo
- Alleen afbeeldingen die gepost worden, in `posts/<YYYY-MM-DD>-<onderwerp>/`.
- In elke postmap staat `post.json` met alleen {"datum","formaat","onderwerp"} (formaat: carrousel, losse_post, foto, video of zo_werkt_wrapp). Geen captions of andere tekst in de repo.
- Fotoposts worden niet in de repo gezet (de foto gaat rechtstreeks via Composio), alleen post.json.
