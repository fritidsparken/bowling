"""Prices, opening hours and destinations from Sumpan Bowling."""

MERIQ = "https://reservations.meriq.com/sbgbowling/"
BOOKING = {
    "bowling": MERIQ + "?go=bowling",
    "dart": MERIQ + "index.asp?go=dart",
    "kalas": MERIQ + "index.asp?go=barnkalas",
    "torsdag": MERIQ + "index.asp?go=pybo",
    "frijay": MERIQ + "index.asp?go=frijay",
    "vip": MERIQ + "index.asp?go=vip",
    "aw": MERIQ + "index.asp?go=aw",
    "lagfest": MERIQ + "index.asp?go=avslutning",
}
SCORING = "https://scoring.se/choose.asp?alley=576"
LANE_STATUS = MERIQ + "index.asp?go=showstatus"
EMAIL = "info@sbgbowling.se"
PHONE = "08-29 13 50"
TEL = "tel:+468291350"
MAP = "https://www.google.com/maps/search/?api=1&query=Sumpan+Bowling%2C+Stationsgatan+1%2C+Sundbyberg"
PDF = "https://www.sbgbowling.se/_files/ugd/5dd2f2_"
INVITATION = PDF + "231e9e0ab7514be0a3d98a5871df4e27.pdf"
HOURS = [
    ("Måndag", "13.00", "21.00"),
    ("Tisdag", "10.00", "21.00"),
    ("Onsdag", "10.00", "21.00"),
    ("Torsdag", "10.00", "22.00"),
    ("Fredag", "13.00", "23.00"),
    ("Lördag", "10.00", "23.00"),
    ("Söndag", "10.00", "18.00"),
]

BOWLING_PRICES = [
    ("Vuxen", "300 kr", "400 kr", "420 kr"),
    ("Ungdom under 18 år", "240 kr", "280 kr", "420 kr"),
    ("Familj eller pensionär", "280 kr", "340 kr", "420 kr"),
]

PARTIES = [
    ("Korv med bröd", 205),
    ("Hamburgare med bröd", 225),
    ("Pannkakor", 225),
]

PACKAGES = [
    {
        "id": "torsdagsbowling", "booking": "torsdag",
        "title": "Bowl your brains out", "price": "170 kr", "unit": "per person vid bokning",
        "lead": "Torsdagar 18.00–22.00 · minst två timmars bowling",
        "copy": "Kör så många rundor ni hinner på torsdagskvällen. Drop-in kostar 129 kr per person och bowling med mat 229 kr per person.",
        "detail": "Fyra bokningsbara banor släpps varje måndag.",
        "action": "Boka torsdagsbowling",
    },
    {
        "id": "frijay", "booking": "frijay",
        "title": "Frijay!", "price": "600 kr", "unit": "per bana",
        "lead": "Fredagar 21.00–23.00 · två timmar",
        "copy": "Spela två timmar på fredagskvällen. Skohyra ingår.",
        "action": "Boka Frijay",
    },
    {
        "id": "after-work", "booking": "aw",
        "title": "After work", "price": "230 kr", "unit": "per person",
        "lead": "Måndag–fredag · minst 3 personer",
        "copy": "Välj en timmes bowling med skor eller 90 minuters dart. Snacks och en valfri dryck ingår i båda alternativen.",
        "action": "Boka after work",
    },
    {
        "id": "vip", "booking": "vip",
        "title": "VIP-bowling", "price": "2 500 kr", "unit": "per timme",
        "lead": "Fyra banor på egen avdelning",
        "copy": "Bowla på en egen del av hallen med stor LED-skärm, skohyra och snacks. Välj musik och video och skicka önskemålen senast dagen innan.",
        "detail": "Tillval: discobowling 200 kr per bokning, välkomstbubbel 85 kr per person och signerbar bowlingkägla 200 kr.",
        "action": "Boka VIP-bowling",
    },
    {
        "id": "lagfest", "booking": "lagfest",
        "title": "Avslutningar & lagfest", "price": "225 kr", "unit": "per person",
        "lead": "Tisdag–fredag · minst 12 personer",
        "copy": "En timmes discobowling, hamburgertallrik med 90 g burgare och 33 cl läsk. Ett paket för lag, skolor och större grupper.",
        "detail": "Tillval per barn: glass 25 kr, snacks 25 kr och godispåse 30 kr.",
        "action": "Boka avslutning",
    },
]

MENU = [
    ("Varmrätter", [
        ("Pannkakor med sylt och grädde", "70 kr"), ("Hamburgertallrik", "110 kr"),
        ("Angusburgare med pommes", "165 kr"), ("Gyrostallrik", "115 kr"),
        ("Chickybits med pommes", "110 kr"), ("Schnitzel med stekt potatis", "140 kr"),
        ("Falukorv med stekt potatis", "120 kr"), ("Vegoburgare", "110 kr"),
        ("Tacobuffé, minst 15 personer", "210 kr/person"),
    ]),
    ("Tilltugg", [
        ("Hotsnacks mellan", "40 kr"), ("Hotsnacks stor", "55 kr"),
        ("Chili- eller jordnötter", "30 kr"), ("Pommes med dipp", "45 kr"),
        ("Toast", "40 kr"), ("Fralla", "25 kr"), ("Varmkorv med bröd", "25 kr"),
        ("Chokladbit", "25 kr"), ("Ölkorv", "35 kr"), ("Pringles eller lantchips", "25 kr"),
    ]),
    ("Alkoholfritt", [
        ("Läsk 33 cl", "32 kr"), ("Läsk 50 cl", "37 kr"), ("Smil 20 cl", "15 kr"),
        ("Powerade 50 cl", "39 kr"), ("Kaffe", "30 kr"), ("Alkoholfri öl 33 cl", "43 kr"),
        ("Alkoholfri cider 33 cl", "43 kr"),
    ]),
    ("Starköl", [
        ("Mariestads 50 cl", "87 kr"), ("Norrlands Guld fat 40 cl", "67 kr"),
        ("Krusovice fat 40 cl", "82 kr"), ("Mellerud 33 cl", "65 kr"),
        ("Wisby Weisse 50 cl", "95 kr"), ("Guldkällan 50 cl", "82 kr"),
        ("A Ship Full of IPA", "75 kr"), ("Menebrea 33 cl", "70 kr"), ("Daura Damm 33 cl", "70 kr"),
    ]),
    ("Cider, vin och övrigt", [
        ("Smirnoff Ice", "87 kr"), ("Briska 33 cl", "72 kr"), ("Hallens vita, glas", "87 kr"),
        ("Hallens röda, glas", "87 kr"), ("Prosecco, glas", "90 kr"), ("Prosecco, flaska", "360 kr"),
    ]),
]

DART_FILES = [
    ("Spelschema", PDF + "f106fa38179d43f3aa2a898d43a17c5a.pdf"),
    ("Tabeller", PDF + "6fdea9d63ce348d296d588a268972ed4.pdf"),
    ("Spelarstatistik", PDF + "7942136ad0f546ccbfe551466927867e.pdf"),
]
DAVIDS_FILES = [
    ("Spelschema", PDF + "ddc16c67462040c5b8d841da3731ffc3.pdf"),
    ("Tabeller", PDF + "2820e4fe1d8944bfa63437d9ad675311.pdf"),
    ("Spelarstatistik", PDF + "0e7b9a8b314645338e99f104e3c56b98.pdf"),
]
CLUBS = [
    ("Sundbybergs IK", "https://sundbybergsik.myclub.se/bowling", 3901, [
        ("Sundbybergs IK", "Mellanallsvenskan", 3, 89370),
        ("Sundbybergs IK dam", "Norra Allsvenskan Dam", 37, 90727),
        ("Sundbybergs IK F1", "Division 1 Norra Svealand", 9, 186549),
        ("Sundbybergs IK F2", "Division 3 Östra Svealand 1", 813, 186550),
        ("Sundbybergs IK B", "Stockholmsligan 1", 694, 123026),
    ]),
    ("BK Raa", "https://www.everysport.com/bowling-herr/lag/bk-raa/123894", 7179, [
        ("BK Raa", "Division 2 Östra Svealand", 15, 90504),
        ("BK Raa B", "Stockholmsligan 3", 696, 91177),
    ]),
    ("Bokaj 76", "https://www.laget.se/BOKAJ76", 7108, [
        ("Bokaj 76", "Division 3 Östra Svealand", 813, 90449),
    ]),
    ("JIF Hagalund", "https://sway.cloud.microsoft/EyuMIAe1W2r3s2l0", 3573, [
        ("JIF Hagalund", "Stockholmsligan 4A", 905, 90459),
    ]),
]
SENIORS = [
    ("Sundbybergs PBK", "https://spbowling.blogg.se/", "Tisdagar 10.00"),
    ("SPF Sundbyberg", "https://www.spfseniorerna.se/distrikt/stockholmsdistriktet/foreningslista/sundbyberg/", "Onsdagar 10.00"),
    ("Solna PBK", "https://solnapbk.se/", "Torsdagar 09.30"),
]
YOUTUBE = "https://www.youtube.com/channel/UCfNO7dmM5JGArmDuqzfoTJg"
OIL = "https://patternlibrary.kegel.net/pattern/2016d291-d052-ec11-8c62-000d3a5afff3"
