import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd

# Credentials
CLIENT_ID = '5e32fcb9aaaf475c9f7985724b94564c'
CLIENT_SECRET = '0b18ab783a194b12b0ab70e1a2c5cb48'
REDIRECT_URI = 'http://localhost:8888/callback'

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope='user-top-read user-library-read playlist-read-private'
))

# Fetch 
recent_tracks = sp.current_user_recently_played(limit=25)

# Extract
for item in recent_tracks['items']:
    track = item['track']
    print(f'Track ID: {track['id']}')
    print(f'Track Name: {track['name']}')
    print()