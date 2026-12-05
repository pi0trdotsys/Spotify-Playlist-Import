# Spotify Playlist Import (re:liked)

**Move your Spotify library to a new account automatically · Automatyczne przenoszenie biblioteki Spotify na nowe konto**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![License](https://img.shields.io/github/license/pi0trdotsys/Spotify-Playlist-Import)](LICENSE)
[![CI](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/language-Python-3776AB)

Useful when changing your Spotify account — automatically transfers your liked songs.

![re:liked desktop app importing liked songs (demo mode)](docs/reliked.png)

## Features

- Transfers your liked songs to a new Spotify account from a CSV export (script or desktop app).
- Desktop app (re:liked): a dark Tkinter app that does the same job as the script, without the terminal.
  - CSV preview with search.
  - Spotify login in the browser.
  - The target account name is shown before import.
  - Skips songs that are already liked.
  - Live progress bar and a retry for failed batches.
  - Demo mode (`--demo`) that walks through the app without login or account changes.
  - Dragging a CSV into the window works when `tkinterdnd2` is installed.
- Client ID and Client Secret can be entered in **Settings** (saved to `.env`).
- Since March 2026 Spotify apps in Development Mode save tracks through `PUT /me/library`; both the scripts and the desktop app use it and fall back to `PUT /me/tracks`.

## Tech stack

- Python, Tkinter (desktop app)
- [spotipy](https://github.com/spotipy-dev/spotipy), python-dotenv
- pandas (CLI scripts), Pillow (desktop app graphics), tkinterdnd2 (optional drag and drop)
- GitHub Actions CI (`python -m compileall` syntax check)

## Getting started

How it works:

1. Export liked songs from your old account to CSV.
2. Run the script (or desktop app) on your new account.
3. It adds all tracks to your liked songs.

### Desktop app

```bash
pip install -r requirements.txt
python spotify_import_gui.py            # real import
python spotify_import_gui.py --demo     # walkthrough without login or account changes
```

> In Development Mode the app owner needs Premium and the new account must be added under **User Management** in the Spotify dashboard.

### Script

**Step 1 — Export with Exportify**

Go to https://exportify.net/, log in with your old account and download **Liked Songs** as CSV.
Save the file as `Liked_Songs.csv` in the project directory.

**Step 2 — Create a Spotify Developer App**

1. Go to https://developer.spotify.com/dashboard/create
2. Fill in the form (name and description can be anything)
3. In the **Redirect URIs** field enter exactly: `http://127.0.0.1:8888/callback`
4. Under **APIs used** check only: **Web API**
   (Web Playback SDK, Android, iOS, Ads API — **not needed**)
5. Save and go to app settings — copy your **Client ID** and **Client Secret**

**Step 3 — Configure `.env`**

Copy the example file and fill in your credentials:

```bash
cp env.example .env
```

Edit `.env`:

```env
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
CSV_FILE=Liked_Songs.csv
```

**Step 4 — Install dependencies**

```bash
pip install spotipy pandas python-dotenv
```

**Step 5 — Run**

```bash
python3 spotify_import_with_credentials.py
```

On first run a browser window will open asking you to authorize.
After logging in you'll be redirected to `http://127.0.0.1:8888/callback` — that's expected.

## Project status

Active

## License

MIT — see [LICENSE](LICENSE).

## Troubleshooting

### `SpotifyOauthError: invalid_client`

Spotipy caches the token in a `.cache` file. If the token expired or the app credentials changed, the refresh fails.

**Fix:** delete the cache and re-run:

```bash
rm -f .cache && python3 spotify_import_with_credentials.py
```

You'll be prompted to log in again via the browser.

### Browser doesn't open

Copy the URL printed in the terminal and paste it manually into your browser.

## .gitignore

Make sure `.env` and `.cache` are in `.gitignore` — don't push credentials to GitHub:

```
.env
.cache
```
