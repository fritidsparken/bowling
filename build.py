"""Generate the static pages served by GitHub Pages."""

from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode

from site_content import (
    BOOKING, BOWLING_PRICES, CLUBS, DART_FILES, DAVIDS_FILES, EMAIL, HOURS,
    INVITATION, LANE_STATUS, MAP, MENU, MERIQ, OIL, PACKAGES, PARTIES, PHONE, SCORING,
    SENIORS, TEL, YOUTUBE,
)

ROOT = Path(__file__).resolve().parent
NAV = [
    ("bowling", "Bowling"), ("barnkalas", "Barnkalas"), ("dart", "Dart"),
    ("paket", "Paket"), ("meny", "Meny"), ("kontakt", "Kontakt"),
]
ACTIONS = [
    ("bowling", "Bowling", "Spela på någon av hallens 12 banor.", "bowling", "bowling"),
    ("barnkalas", "Barnkalas", "Fira med discobowling, mat och glass.", "kalas", "kalas"),
    ("dart", "Dart", "Sikta på tre självräknande tavlor med riktiga pilar.", "dart", "dart"),
]
PHOTO_ALTS = {
    "hero": "Vänner umgås vid ett bord med bowlingbanorna i bakgrunden",
    "bowling": "En bowlare släpper ett bärnstensfärgat klot",
    "dart": "Två vänner spelar dart vid en klassisk darttavla",
    "kalas": "Barn firar födelsedag i en bowlinghall",
    "food": "Hamburgare med pommes i varmt ljus",
    "minigolf": "Illustration av en minigolfbana med boll och putter",
}
ARROW = '<span class="external-arrow" aria-hidden="true"></span>'
NEXT = '<span aria-hidden="true">→</span>'


def link(label, href, style="primary", *, arrow=NEXT, opens_booking=False):
    extra = ' data-open-booking aria-haspopup="dialog"' if opens_booking else ""
    return f'<a class="button button--{style}" href="{escape(href, quote=True)}"{extra}>{escape(label)} {arrow}</a>'


def external(label, href, style="outline"):
    return link(label, href, style, arrow=ARROW)


def booking(label, kind):
    return link(label, BOOKING[kind], "booking", arrow=ARROW, opens_booking=True)


def photo(base, name, *, priority=False, lazy=True):
    loading = 'fetchpriority="high"' if priority else 'loading="lazy"' if lazy else 'loading="eager"'
    return (
        f'<img src="{base}assets/{name}.webp" '
        f'alt="{PHOTO_ALTS[name]}" {loading} decoding="async">'
    )


def email_link(subject=""):
    return f"mailto:{EMAIL}" + (f"?subject={quote(subject)}" if subject else "")


def brand(base):
    return f'''<a class="brand" href="{base}" aria-label="Sumpan Bowling, startsida">
      <img src="{base}assets/sumpan-bowling-logo.webp" alt="" width="640" height="154">
    </a>'''


def header(base, page):
    links = "".join(
        f'<a href="{base}{slug}/"{" aria-current=\"page\"" if page == slug else ""}>{label}</a>'
        for slug, label in NAV
    )
    return f'''<header class="site-header">
      <div class="utility">
        <div class="wrap utility-inner">
          <a href="{base}kontakt/">Stationsgatan 1, Sundbyberg</a>
          <div><a href="{base}tavlingsbowling/">Tävlingsbowling</a>
            <a href="{SCORING}">Live Scoring {ARROW}</a></div>
        </div>
      </div>
      <div class="wrap nav-shell">
        {brand(base)}
        <nav id="site-nav" class="nav" aria-label="Huvudmeny">
          {links}
          <a class="nav-extra" href="{base}tavlingsbowling/">Tävlingsbowling</a>
          <a class="nav-extra" href="{SCORING}">Live Scoring {ARROW}</a>
        </nav>
        <div class="nav-actions">
          {booking("Boka nu", "bowling")}
          <button type="button" class="menu-toggle" aria-label="Öppna meny" aria-expanded="false" aria-controls="site-nav" hidden>
            <span class="menu-icon" aria-hidden="true"></span><span class="menu-label">Meny</span>
          </button>
        </div>
      </div>
    </header>'''


def footer(base):
    return f'''<footer class="site-footer">
      <div class="wrap footer-grid">
        <div>{brand(base)}<p>Bowling, dart och mat i Sundbyberg.</p></div>
        <div><h2>Besök oss</h2><address>Stationsgatan 1<br>172 68 Sundbyberg</address>
          <a href="{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a>
          <div class="footer-social"><a href="https://www.instagram.com/sbgbowling/">Instagram {ARROW}</a>
            <a href="https://www.facebook.com/sbgbowling/">Facebook {ARROW}</a></div></div>
        <div><h2>Hitta på sidan</h2><a href="{BOOKING['bowling']}" data-open-booking aria-haspopup="dialog">Boka online {ARROW}</a>
          <a href="{base}kontakt/#oppettider">Öppettider</a><a href="{base}bowling-solna/">Bowling nära Solna</a>
          <a href="{base}tavlingsbowling/">Tävlingsbowling</a><a href="{SCORING}">Live Scoring {ARROW}</a></div>
      </div>
      <div class="wrap footer-bottom"><small>Testversion av webbplatsen · Bilderna är illustrationer</small>
        <a href="https://www.sbgbowling.se/">Sumpan Bowling {ARROW}</a></div>
    </footer>'''


def document(page, title, description, body, *, css_version, script_version):
    base = "../" if page else "./"
    return f'''<!doctype html>
<html lang="sv">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#10271b">
  <title>{escape(title)} | Sumpan Bowling</title>
  <link rel="icon" href="{base}assets/sumpan-bowling-icon.png" type="image/png" sizes="32x32">
  <link rel="stylesheet" href="{base}styles.css?v={css_version}">
  <script defer src="{base}site.js?v={script_version}"></script>
</head>
<body>
  <a class="skip-link" href="#main">Hoppa till innehållet</a>
  {header(base, page)}
  <main id="main">
    {body}
  </main>
  {footer(base)}
  <dialog class="booking-dialog" aria-labelledby="booking-title" data-booking-dialog>
    <div class="booking-dialog__bar">
      <h2 id="booking-title">Boka tid</h2>
      <a href="{MERIQ}" target="_blank" rel="noopener" data-booking-external>Öppna i ny flik {ARROW}</a>
      <form method="dialog">
        <button type="submit" class="booking-dialog__close" aria-label="Stäng bokningen" autofocus>×</button>
      </form>
    </div>
    <div class="booking-dialog__content" data-booking-content>
      <p class="booking-dialog__status" role="status" data-booking-status hidden>Laddar bokningskalendern…</p>
      <template data-booking-template>
        <iframe class="booking-dialog__frame" title="Meriqs bokningskalender" data-booking-frame></iframe>
      </template>
    </div>
  </dialog>
</body>
</html>
'''


def opening_status(base, css_class=""):
    hours = ",".join(f"{opens}-{closes}" for _, opens, closes in HOURS)
    return (f'<a class="opening {css_class}" href="{base}kontakt/#oppettider" data-opening-status="{hours}">'
            '<span class="opening-dot" aria-hidden="true"></span>'
            '<span data-opening-text>Se öppettider</span></a>')


def home(base):
    quick_links = "".join(
        f'<a class="quick-link button--booking" href="{BOOKING[kind]}" data-open-booking aria-haspopup="dialog"><span>{name}</span>{ARROW}</a>'
        for _, name, _, kind, _ in ACTIONS
    )
    cards = "".join(
        f'''<a class="activity-card" href="{base}{slug}/">
          <div class="activity-photo">{photo(base, image, lazy=False)}</div>
          <div class="activity-copy"><div><h3>{name}</h3><p>{description}</p></div>
            <span class="circle-arrow" aria-hidden="true">{ARROW}</span></div>
        </a>'''
        for slug, name, description, _, image in ACTIONS
    )
    return f'''<section class="home-hero">
      <div class="hero-media">{photo(base, "hero", priority=True)}</div>
      <a class="minigolf-banner" href="{base}minigolf/" aria-labelledby="minigolf-title minigolf-status">
        <img src="{base}assets/minigolf.webp" alt="" width="1440" height="720" decoding="async">
        <span class="wrap minigolf-banner-inner">
          <span class="minigolf-banner-copy">
            <span id="minigolf-status">Öppnar snart</span>
            <strong id="minigolf-title">Minigolf</strong>
          </span>
          <span class="minigolf-banner-link">Läs mer {NEXT}</span>
        </span>
      </a>
      <div class="wrap hero-inner">
        <div class="hero-copy">
          {opening_status(base)}
          <h1>Sumpans<br>Bowling</h1>
          <p>Bowling, dart och god mat mitt i Sundbyberg.</p>
          <div class="button-row">
            {booking("Boka nu", "bowling")}
            {link("Se våra paket", base + "paket/", "on-dark")}
          </div>
        </div>
      </div>
    </section>
    <div class="wrap quick-wrap">
      <nav class="quick-booking" aria-label="Snabbbokning">
        <p>Boka direkt</p>{quick_links}
        <a class="quick-link quick-link--more button--booking" href="{MERIQ}" data-open-booking aria-haspopup="dialog"><span>Alla bokningar</span>{ARROW}</a>
      </nav>
    </div>
    <section class="activities section wrap" id="aktiviteter" aria-labelledby="activities-title">
      <div class="activities-intro">
        <div class="section-heading">
          <h2 id="activities-title">Vad är ni<br>sugna på?</h2>
          <p>En strike, ett bullseye eller hela kalaset. Välj vad ni vill göra.</p>
        </div>
        <div class="roll-scene" data-roll-scene aria-hidden="true">
          <div class="roll-lanes"></div>
          <img class="roll-ball" src="{base}assets/ball.webp" alt="" loading="lazy" width="480" height="480">
        </div>
      </div>
      <div class="activity-grid">{cards}</div>
    </section>
    <section class="food-feature" aria-labelledby="food-title">
      <div class="food-media">{photo(base, "food")}</div>
      <div class="wrap food-inner">
        <div class="food-copy">
          <h2 id="food-title">Mat, dryck<br>&amp; after work</h2>
          <p>Ta en burgare mellan rundorna eller samla hela gänget för bowling, mat och en kväll ihop.</p>
          <div class="button-row">
            {link("Se våra paket", base + "paket/")}
            {link("Se menyn", base + "meny/", "on-dark")}
          </div>
        </div>
      </div>
    </section>
    <section class="section wrap home-end">
      <div>
        <h2>Mitt i Sumpan.</h2>
        <p>Stationsgatan 1, nära Sundbybergs station.</p>
        {link("Hitta hit & öppettider", base + "kontakt/", "outline")}
      </div>
      <div class="live-card">
        <h3>Följ spelet</h3><p>Se resultat live och hitta lokala lag, serier och tävlingar.</p>
        <div class="button-row">{external("Live Scoring", SCORING)}
          {link("Tävlingsbowling", base + "tavlingsbowling/", "outline")}</div>
      </div>
    </section>'''


def minigolf(base):
    return page_intro(
        base, "Minigolf", "Öppnar snart", "minigolf",
        actions=link("Kontakta oss om minigolf", base + "kontakt/", "on-dark"),
    )


def page_intro(base, title, text, image=None, actions=""):
    visual = f'<div class="subhero-photo">{photo(base, image, priority=True)}</div>' if image else ""
    return f'''<section class="subhero{" subhero--plain" if not image else ""}">
      {visual}<div class="wrap subhero-inner">
        <p class="breadcrumbs"><a href="{base}">Startsida</a> <span aria-hidden="true">/</span> {escape(title)}</p>
        <h1>{escape(title)}</h1>
        <p class="subhero-lead">{escape(text)}</p>
        {f'<div class="button-row">{actions}</div>' if actions else ""}
      </div>
    </section>'''


def price_rows(rows):
    return '<dl class="price-list">' + "".join(
        f"<div><dt>{escape(name)}</dt><dd>{escape(value)}</dd></div>" for name, value in rows
    ) + "</dl>"


def faq(rows):
    return '<div class="faq">' + "".join(
        f"<details><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>"
        for question, answer in rows
    ) + "</div>"


def documents(rows):
    return '<div class="button-row">' + "".join(
        external(label + " (PDF)", url) for label, url in rows
    ) + "</div>"


def bowling_prices():
    headers = ["Grupp", "Vardagar före 16.00", "Kvällar och helger", "Discobowling"]
    rows = "".join(
        f'<tr><th scope="row">{values[0]}</th>' + "".join(f"<td>{price}</td>" for price in values[1:]) + "</tr>"
        for values in BOWLING_PRICES
    )
    return f'''<div class="table-scroll" tabindex="0" role="region" aria-label="Bowlingpriser">
      <table class="prices-table"><caption>Pris per bana och timme</caption>
        <thead><tr>{"".join(f'<th scope="col">{label}</th>' for label in headers)}</tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p>Vi rekommenderar 3–4 spelare per bana. Familjepriset gäller när minst en spelare är under 18 år.</p>
    <p>Discobowling fredag och lördag från 19.00. Skohyra 20 kr per person, gratis för barn och pensionärer.</p>'''


def bowling(base, *, solna=False):
    title = "Bowling nära Solna" if solna else "Bowling i Sundbyberg"
    lead = ("Tolv bowlingbanor, dart och mat på Stationsgatan 1, en kort resa från Solna."
            if solna else "Tolv banor, discobowling på helgen och plats för familjen, vännerna och kollegorna.")
    more = (
        f'''<h2>Ta er hit från Solna</h2><p>Ta Tvärbanan från Solna station till Sundbybergs centrum.
        Hallen ligger nära Sundbybergs station.</p><div class="button-row">
        {link("Hitta till hallen", base + "kontakt/", "outline")}
        {link("Barnkalas", base + "barnkalas/", "outline")}
        {link("Företagsevent & after work", base + "paket/", "outline")}
        {link("Dart", base + "dart/", "outline")}</div>'''
        if solna else
        f'''<h2>Vanliga frågor</h2>{faq([
            ("Hur bokar jag en bana?", "Välj Boka bowling. I Meriq ser du lediga tider och banor."),
            ("När är det discobowling?", "Fredag och lördag från 19.00. Boka bana som vanligt."),
            ("Varför finns det flera priser?", "Vardagar före 16.00 kostar mindre. Kvällar, helger och discobowling har egna priser."),
            ("Finns det staket för barn?", "Ja, personalen kan fälla upp staket på banan. Säg till när ni kommer."),
            ("Hur använder jag Epassi?", "Boka som vanligt och betala bowlingen med Epassi på plats."),
        ])}
        {link("Bowling nära Solna", base + "bowling-solna/", "outline")}'''
    )
    return f'''{page_intro(base, title, lead, "bowling", booking("Boka bowling", "bowling"))}
    <section class="section wrap content-wrap"><h2>Bowlingpriser</h2>{bowling_prices()}
      <div class="callout"><h3>Friskvård med Epassi</h3><p>Boka en tid online och betala med ditt friskvårdsbidrag på plats.</p></div>
      {booking("Se lediga bowlingbanor", "bowling")}
    </section>
    <section class="section section--alt"><div class="wrap content-wrap">{more}</div></section>'''


def dart(base):
    return f'''{page_intro(base, "Dart i Sundbyberg", "Tre självräknande tavlor, riktiga pilar och tid för en returmatch.", "dart", booking("Boka dart", "dart"))}
    <section class="section wrap split">
      <div><h2>Dartpriser</h2><p>Pris per tavla och timme. Vi rekommenderar 2–4 spelare per tavla.</p>
        {price_rows([("Vardagar före 16.00", "180 kr"), ("Kvällar och helger", "270 kr")])}
        {booking("Se lediga darttider", "dart")}</div>
      <div class="callout"><h2>After work med dart</h2><p>90 minuter dart, snacks och en valfri dryck. Måndag–fredag för minst tre personer.</p>
        <p class="feature-price">230 kr <small>per person</small></p>{booking("Boka after work med dart", "aw")}</div>
    </section>
    <section class="section section--alt"><div class="wrap content-wrap">
      <h2>Vanliga frågor</h2>{faq([
        ("Hur fungerar självräknande dart?", "Systemet registrerar träffarna och visar poängen direkt på en skärm."),
        ("Behöver jag ta med pilar?", "Du kan låna pilar på plats eller spela med dina egna."),
        ("Är det riktiga darttavlor?", "Ja, ni kastar vanliga dartpilar på riktiga tavlor."),
      ])}
      <h2 id="dartligan">Dartligan</h2><p>Följ matcher, tabeller och spelarstatistik.</p>{documents(DART_FILES)}
    </div></section>'''


def parties(base):
    cards = "".join(
        f'''<article class="info-card"><h3>Kalaspaket {number}</h3>
          <p class="feature-price">{cost} kr <small>per barn</small></p>
          <ul class="checklist"><li>En timme discobowling</li><li>{meal}</li>
            <li>Dryck 33 cl</li><li>Kulglass med tillbehör</li></ul>
          {booking(f"Boka kalaspaket {number}", "kalas")}</article>'''
        for number, (meal, cost) in enumerate(PARTIES, start=1)
    )
    return f'''{page_intro(base, "Barnkalas", "Födelsedagsfirande med discobowling, mat och glass. Från 6 barn, rekommenderad ålder från 7 år.", "kalas", booking("Boka barnkalas", "kalas"))}
    <section class="section wrap"><h2>Välj kalaspaket</h2><div class="card-grid">{cards}</div></section>
    <section class="section section--alt"><div class="wrap split">
      <div><h2>Så går kalaset till</h2><ol class="steps">
        <li><strong>Boka för antalet ni vill bjuda.</strong> Välj en kalastid i Meriq.</li>
        <li><strong>Bekräfta under veckan före kalaset.</strong> Meddela hallen det slutliga antalet och eventuell specialkost.</li>
        <li><strong>Kom och fira.</strong> På kalasdagen betalar ni för de barn som deltar.</li>
      </ol><div class="button-row">{booking("Boka kalas", "kalas")}{external("Inbjudningskort (PDF)", INVITATION)}</div></div>
      <div class="callout"><h2>Tillval</h2>{price_rows([("Pommes frites", "25 kr/barn"), ("Snacks", "25 kr/barn"), ("Godispåse", "30 kr/barn")])}
        <p>Frågor om ert kalas? <a href="{TEL}">Ring {PHONE}</a>.</p></div>
    </div></section>'''


def packages(base):
    jump = "".join(f'<a href="#{item["id"]}">{item["title"]}</a>' for item in PACKAGES)
    cards = []
    for item in PACKAGES:
        detail = f'<p class="muted">{item["detail"]}</p>' if "detail" in item else ""
        cards.append(f'''<article id="{item["id"]}" class="info-card">
          <h3>{item["title"]}</h3><p class="feature-price">{item["price"]} <small>{item["unit"]}</small></p>
          <p class="card-lead">{item["lead"]}</p><p>{item["copy"]}</p>{detail}
          {booking(item["action"], item["booking"])}
        </article>''')
    return f'''{page_intro(base, "Paket & event", "Från en spontan torsdagsrunda till en hel bowlingavdelning för ert gäng.", "hero", link("Hitta ert paket", "#paketen"))}
    <section class="section wrap" id="paketen"><h2>Paket och erbjudanden</h2>
      <nav class="chips" aria-label="Hoppa till paket">{jump}<a href="#mat-dryck">Mat &amp; dryck</a></nav>
      <div class="card-grid card-grid--packages">{"".join(cards)}
        <article class="info-card info-card--dark"><h3>Eget upplägg</h3>
          <p>Planerar ni en konferensaktivitet, en skolavslutning eller något annat för ett större sällskap? Kontakta hallen så kan ni diskutera vad som passar.</p>
          {link("Skicka gruppförfrågan", email_link("Förfrågan om gruppevent"), "booking")}
          <a href="{TEL}">Ring {PHONE}</a>
        </article>
      </div>
    </section>
    <section class="section section--alt" id="mat-dryck"><div class="wrap split">
      <div><h2>Mat till gruppen</h2><p>Tacobuffé för minst 15 personer.</p><p class="feature-price">210 kr <small>per person</small></p>
        <div class="button-row">{link("Fråga om tacobuffé", email_link("Förfrågan om tacobuffé"), "booking")}
          {link("Hela menyn", base + "meny/", "outline")}</div></div>
      <div><h2>Dryckespaket</h2>
        {price_rows([("En valfri dryck", "75 kr/person"), ("En valfri dryck och mousserande vin vid ankomst", "160 kr/person"), ("Två valfria drycker och mousserande vin vid ankomst", "215 kr/person")])}
        {link("Fråga om dryckespaket", email_link("Förfrågan om dryckespaket"), "booking")}</div>
    </div></section>'''


def menu(base):
    cards = "".join(f'<section class="info-card menu-card"><h2>{title}</h2>{price_rows(rows)}</section>' for title, rows in MENU)
    return f'''{page_intro(base, "Mat & dryck", "Burgare och varmrätter för hungriga spelare, tilltugg till banan och dryck för hela sällskapet.", "food", link("Se mat- och spelpaket", base + "paket/#mat-dryck"))}
    <div class="section wrap menu-grid">{cards}</div>
    <section class="section section--alt"><div class="wrap content-wrap">
      <h2>Äta tillsammans?</h2><p>Kombinera mat med barnkalas, after work eller en kväll på banorna.</p>
      <div class="button-row">{link("Barnkalas", base + "barnkalas/", "outline")}
        {link("After work & paket", base + "paket/", "outline")}{link("Bowling", base + "bowling/", "outline")}</div>
    </div></section>'''


def competition(base):
    matches = []
    for name, club_url, club_id, teams in CLUBS:
        team_links = []
        for team, division, division_id, team_id in teams:
            query = urlencode({
                "clubId": club_id, "divisionId": division_id, "seasonId": 2026,
                "showTeamDetails": "true", "showTeamDivisionTable": "true", "teamId": team_id,
            })
            url = escape("https://bits.swebowl.se/seriespel?" + query, quote=True)
            team_links.append(f'<li><a href="{url}">{team}<span>{division} {ARROW}</span></a></li>')
        matches.append(f'<article class="info-card"><h3><a href="{club_url}">{name} {ARROW}</a></h3><ul class="team-list">{"".join(team_links)}</ul></article>')
    seniors = "".join(
        f'<article class="info-card"><h3><a href="{url}">{name} {ARROW}</a></h3><p>{practice}</p></article>'
        for name, url, practice in SENIORS
    )
    return f'''{page_intro(base, "Tävlingsbowling", "Hitta lokala bowlingklubbar, följ serierna och se vad som händer på banorna.", "bowling", external("Live Scoring", SCORING, "primary") + external("Banstatus", LANE_STATUS, "on-dark"))}
    <section class="section wrap"><h2>Bowlingklubbar &amp; serier</h2><div class="card-grid card-grid--packages">{"".join(matches)}</div></section>
    <section class="section section--alt"><div class="wrap"><h2>Pensionärsklubbar</h2><div class="card-grid">{seniors}</div></div></section>
    <section class="section wrap split">
      <div><h2>Davids Cup</h2><p>Tvåmannalag möts på måndagar under säsongen med singel- och dubbelmatcher i varje omgång.</p>{documents(DAVIDS_FILES)}</div>
      <div><h2>För tävlingsbowlare</h2><p>Se matcher och tävlingar eller läs om oljeprofilen på banorna.</p>
        <div class="button-row">{external("Youtube-kanal", YOUTUBE)}{external("Oljeprofil", OIL)}</div></div>
    </section>'''


def contact(base):
    rows = "".join(
        f'<div data-day="{index}"><dt>{day}</dt><dd>{start}–{end}</dd></div>'
        for index, (day, start, end) in enumerate(HOURS)
    )
    return f'''{page_intro(base, "Kontakt & öppettider", "Du hittar hallen på Stationsgatan 1, nära Sundbybergs station.", actions=external("Visa på karta", MAP, "primary") + link(f"Ring {PHONE}", TEL, "on-dark"))}
    <section class="section wrap split">
      <div class="info-card" id="oppettider"><h2>Öppettider</h2>{opening_status(base, "opening--light")}
        <dl class="price-list hours-list">{rows}</dl><p>Ordinarie öppettider. Ring hallen vid frågor om helgdagar.</p>
      </div>
      <div class="info-card"><h2>Hitta till Sumpan Bowling</h2>
        <address>Stationsgatan 1<br>172 68 Sundbyberg</address>
        <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <div class="button-row">{external("Vägbeskrivning", MAP)}{link("Maila hallen", email_link(), "outline")}</div>
      </div>
    </section>
    <section class="section section--alt"><div class="wrap content-wrap"><h2>Skicka ett meddelande</h2>
      <form class="contact-form" data-contact-form hidden action="mailto:{EMAIL}">
        <label>Namn <input name="name" required autocomplete="name" maxlength="100"></label>
        <label>E-post <input name="email" type="email" required autocomplete="email" maxlength="254"></label>
        <label>Ämne <input name="subject" required maxlength="120"></label>
        <label>Meddelande <textarea name="message" required rows="5" maxlength="1500"></textarea></label>
        <p>Ditt meddelande öppnas i din e-postapp där du kan skicka det.</p>
        <div><button class="button button--primary" type="submit">Öppna i e-postappen {ARROW}</button></div>
      </form>
      <p>Du kan även använda <a href="https://www.sbgbowling.se/kontakt">hallens kontaktformulär</a>.</p>
    </div></section>'''


def booking_page(base):
    cards = []
    for slug, name, desc, kind, _ in ACTIONS:
        cards.append(f'''<article class="info-card"><h3>{name}</h3><p>{desc}</p>
          <div class="button-row">{booking(f"Boka {name.lower()}", kind)}
          {link("Priser och info", base + slug + "/", "outline")}</div></article>''')
    package_links = "".join(
        f'<article class="info-card"><h3>{item["title"]}</h3><p>{item["lead"]}</p>'
        f'<div class="button-row">{booking(item["action"], item["booking"])}'
        f'{link("Om paketet", base + "paket/#" + item["id"], "outline")}</div></article>'
        for item in PACKAGES
    )
    return f'''{page_intro(base, "Boka hos Sumpan Bowling", "Välj aktivitet eller paket. Lediga tider och bokningsbekräftelse får du i Meriq.")}
    <section class="section wrap"><h2>Välj aktivitet</h2><div class="card-grid">{"".join(cards)}</div></section>
    <section class="section section--alt"><div class="wrap"><h2>Boka ett paket</h2>
      <div class="card-grid card-grid--packages">{package_links}
        <article class="info-card info-card--dark"><h3>Företag och större sällskap</h3>
          <p>Fråga om ett eget upplägg, gruppmeny eller dryckespaket.</p>
          {link("Skicka förfrågan", email_link("Förfrågan om gruppevent"), "booking")}
          <a href="{TEL}">Ring {PHONE}</a></article>
      </div>
    </div></section>'''


def build():
    css_version = sha256((ROOT / "styles.css").read_bytes()).hexdigest()[:12]
    script_version = sha256((ROOT / "site.js").read_bytes()).hexdigest()[:12]
    pages = [
        ("", "Bowling, dart och event i Sundbyberg", "Boka bowling, dart, barnkalas och after work på Stationsgatan 1 i Sundbyberg.", home),
        ("bowling", "Bowling i Sundbyberg", "Boka en av tolv banor och se priser för bowling och discobowling.", bowling),
        ("dart", "Dart i Sundbyberg", "Boka självräknande dart i Sundbyberg och hitta dartligans resultat.", dart),
        ("minigolf", "Minigolf", "Minigolf öppnar snart hos Sumpan Bowling.", minigolf),
        ("barnkalas", "Barnkalas i Sundbyberg", "Boka bowlingkalas med mat, dryck och glass och ladda ner ett inbjudningskort.", parties),
        ("paket", "Paket & event", "Hitta after work, företagsevent, lagfest, VIP-bowling och andra paket.", packages),
        ("meny", "Mat & dryck", "Se hela menyn med varmrätter, tilltugg och dryck.", menu),
        ("tavlingsbowling", "Tävlingsbowling", "Bowlingklubbar, serier, Davids Cup och Live Scoring.", competition),
        ("kontakt", "Kontakt & öppettider", "Öppettider, adress, telefon och kontakt för Sumpan Bowling i Sundbyberg.", contact),
        ("bowling-solna", "Bowling nära Solna", "Bowling, dart och event nära Solna. Se priser och boka bana.", lambda base: bowling(base, solna=True)),
        ("boka", "Boka bowling, dart och paket", "Boka bowling, dart, barnkalas och paket hos Sumpan Bowling via Meriq.", booking_page),
    ]
    for slug, title, description, render in pages:
        directory = ROOT / slug
        directory.mkdir(exist_ok=True)
        (directory / "index.html").write_text(
            document(
                slug, title, description, render("../" if slug else "./"),
                css_version=css_version, script_version=script_version,
            ),
            encoding="utf-8",
        )


if __name__ == "__main__":
    build()
