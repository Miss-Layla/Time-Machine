from bs4 import BeautifulSoup
import requests
from unicodedata import normalize
from typing import List, Dict, Any
import logging

logger = logging.getLogger("spoty")

header_client = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

def norm(s:str)->str:
# Editing the text, so scraping can finde any names, excluding the words, I don't want to save for later.
    s = normalize("NFKC", s)
    s = s.replace("’", "'")
    s = " ".join(s.split())
    return  s.casefold()

BLOCK = {norm(x) for x in [
    "Gains in Weekly Performance",
    "Additional Awards",
    "Producer(s)",
    "Imprint/Label",
]}


def extract_artists(soup) -> list[str]:
#This function only return the artists name, for later search in Spotify
    artists = soup.select('span.c-label a[href*="/artist/"]')
    logger.info(f"Found {len(artists)} artists")
    return [a.getText(strip=True) for a in artists]


def extract_songs(soup) -> list[str]:
#Extract the song titel, by scraping, formatted stored in list for playlist later.
    songs = []
    try:
        for tag in soup.select('h3#title-of-a-story'):
            s = " ".join(tag.getText().split())
            if s and norm(s) not in BLOCK:
                songs.append(s)
        return songs
    except AttributeError:
        logger.info(f"No songs found: {songs}")
        return []


def billboard_100():
#Asking user what date he wants to travel to. Using bs for
# web Scrap on the Billboard web, to get all the titels and songs, from the date.
    date = input("📅 Enter date (YYYY-MM-DD): ")
    url = f"https://www.billboard.com/charts/hot-100/{date}"

    response = requests.get(url, headers=header_client)
    response.raise_for_status()
    logger.info(f"Billboard 100 chart: {response.url}")

    soup = BeautifulSoup(response.text, "lxml")

    artists = extract_artists(soup)
    songs = extract_songs(soup)


    logger.info("🎵 Billboard Top 100 Songs:")
    for i, (artist, song) in enumerate(zip(artists, songs), 1):
        logger.info(f"{i:>2}. {artist} – {song}")
    return list(zip(artists, songs))












