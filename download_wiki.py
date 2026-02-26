import os
import requests
from tqdm import tqdm

BASE_URL = "https://starwars.fandom.com/wiki/"
MOBILE_SUFFIX = "?mobileaction=toggle_view_mobile"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9",
}

PAGES = [
    "Luke_Skywalker",
    "Darth_Vader",
    "Leia_Organa",
    "Han_Solo",
    "Obi-Wan_Kenobi",
    "Yoda",
    "Palpatine",
    "Boba_Fett",
    "Anakin_Skywalker",
    "Lando_Calrissian",
    "Tatooine",
    "Naboo",
    "Coruscant",
    "Hoth",
    "Endor",
    "Mustafar",
    "Alderaan",
    "Dagobah",
    "Death_Star",
    "Lightsaber",
    "Millennium_Falcon",
    "X-wing_starfighter",
    "TIE_fighter",
    "Hyperdrive",
    "The_Force",
    "Jedi_Order",
    "Sith",
    "Galactic_Empire",
    "Rebel_Alliance",
    "Clone_Wars",
    "Order_66"
]

OUTPUT_DIR = "raw_docs"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def fetch_page(title):
    url = "https://starwars.fandom.com/api.php"

    params = {
        "action": "parse",
        "page": title,
        "prop": "text",
        "format": "json"
    }

    r = requests.get(url, params=params)
    data = r.json()

    html = data["parse"]["text"]["*"]

    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text()
    return text


for page in tqdm(PAGES):
    text = fetch_page(page)

    if text:
        filename = os.path.join(OUTPUT_DIR, page + ".md")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text)

print("Done. Files saved to raw_docs/")
