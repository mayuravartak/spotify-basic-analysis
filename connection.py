import os
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import json

# --- PUT YOUR CREDENTIALS HERE ---
client_id = os.getenv("spotify_client_id_0")
client_secret = os.getenv("spotify_client_secret_0")

# Authenticate using client credentials (NO USER LOGIN)
auth_manager = SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
)

sp = spotipy.Spotify(auth_manager=auth_manager)

######################################

#test
results = sp.search(q="track:A", type="track", limit=3)
print(results.keys())

