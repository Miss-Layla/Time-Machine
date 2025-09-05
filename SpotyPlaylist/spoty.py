import os
import requests
from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from spotipy.exceptions import SpotifyException
from billboard import *
import logging


logger = logging.getLogger("spoty")

load_dotenv()

redirect_uri = 'http://127.0.0.1:8888/callback'
auth_endpoint =  'https://accounts.spotify.com/authorize'

def get_token():
    try:
        sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
                client_id=os.environ["CLIENT_ID"],
                client_secret=os.environ["SECRET_ID"],
                redirect_uri=redirect_uri,
                scope="playlist-modify-private user-library-read",
                show_dialog=True,
                cache_path="token.txt",
                username="Lea"
            )
        )
        logger.info("✅ Spotify token obtained.")
        return sp
    except SpotifyException as e:
        logger.error(f"❌ Spotify token error: {e}")
        return None

def search_songs_and_create_playlist(sp, billboard_data, date):
    from spotipy.exceptions import SpotifyException

    song_uris = []
    user_id = sp.current_user()["id"]

    for artist, song in billboard_data:
        query = f"track:{song} artist:{artist}"
        try:
            result = sp.search(q=query, type="track", limit=1)
            tracks = result["tracks"]["items"]
            if tracks:
                uri = tracks[0]["uri"]
                song_uris.append(uri)
                logger.info(f"✅ Found: {artist} – {song}")
            else:
                logger.warning(f"❌ Not found: {artist} – {song}")
        except SpotifyException as ex:
            logger.error(f"⚠️ Spotify error for {artist} – {song}: {ex}")

    if song_uris:
        add_song_to_playlist(sp, song_uris, date, user_id)
    else:
        logger.warning("❗ No valid songs found – Playlist not created.")

def add_song_to_playlist(sp, song_uris, date, user_id):
    try:
        playlist = sp.user_playlist_create(
            user=user_id,
            name="TimeMachine 🎶",
            public=False,
            description="A journey back in time – the Billboard Hot 100."
        )
    # Adding songs found into the new playlist
        sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)
    except SpotifyException as ex:
        logger.warning(f"⚠️ Playlist creation failed: {ex}")








