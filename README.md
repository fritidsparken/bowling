# Sumpan Bowling

[Öppna hemsidan via GitHub Pages](https://fritidsparken.github.io/bowling/)

Testversion för en ny webbplats till Sumpan Bowling. De färdiga HTML-sidorna finns i repot och kan serveras som statiska filer. Logotypen och flikikonen kommer från [Sumpan Bowlings webbplats](https://www.sbgbowling.se/). Strikey-figuren kommer från [Sveriges Bowlinghallars Förbund](https://www.sbhf.se/om-sbhf/strikey). Övriga bilder är genererade illustrationer.

## Testa på datorn

Kör i repots rot med Python 3 installerat.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Öppna [localhost:8000](http://localhost:8000). Avsluta servern med Ctrl+C.

## Ändra innehållet

- `site_content.py` innehåller priser, ordinarie öppettider, menyer, paket och länkar.
- `build.py` innehåller sidmallar och övriga texter. Kör `python3 build.py` efter ändringar i Python-filerna för att uppdatera HTML-sidorna.
- `styles.css` och `site.js` styr layout och beteende.

Information och bokningslänkar hämtades från [Sumpan Bowling](https://www.sbgbowling.se/) den 27 november 2026. Bokningar, lediga tider och bekräftelser hanteras av hallens Meriq. Egen gruppbokning skickas som en förfrågan. Kontaktformuläret öppnar besökarens e-postapp och länkar också till hallens kontaktformulär.

## GitHub Pages

Välj **Deploy from a branch**, grenen **main** och mappen **/(root)** i [repots Pages-inställningar](https://github.com/fritidsparken/bowling/settings/pages). Använd adressen som visas där när publiceringen är klar. Testsidorna är märkta med `noindex`.
