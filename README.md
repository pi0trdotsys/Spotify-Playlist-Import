<div align="center">

# re:liked

**Moves your liked songs to a new Spotify account, without clicking every heart again.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pi0trdotsys/Spotify-Playlist-Import)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/releases/latest)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/Spotify-Playlist-Import)](LICENSE)

[Report a problem](https://github.com/pi0trdotsys/Spotify-Playlist-Import/issues)

</div>

Changing your Spotify account normally means starting with an empty **Liked Songs** list. re:liked reads the list from a CSV export of your old account and adds every song to the new one. You can use a desktop app or a script in the terminal. It only adds songs: nothing is removed from either account.

## Screenshots

![The re:liked window during an import in demo mode: the CSV file, the target account and a progress bar on the left, the list of songs on the right](docs/reliked.png)

## Features

- **Desktop app:** pick the CSV, connect the new account and watch the progress, without the terminal.
- **Preview with search:** check the songs, the total length and the number of artists before anything is sent.
- **Target account shown first:** you see its name before the import, so the songs do not land on the wrong account.
- **No duplicates:** songs you already like are skipped, so you can stop an import and resume it later.
- **Order kept:** the app adds the oldest songs first, so the newest stay at the top of the list.
- **Retry for failed batches:** a failed batch is sent once more automatically, and one button repeats whatever is still missing.
- **Demo mode:** `--demo` walks you through the whole app without a login and without touching any account.
- **Drag and drop:** drop the CSV onto the window (this needs `tkinterdnd2`, which is in `requirements.txt`).
- **Settings in the app:** enter the Client ID and Client Secret in a window instead of editing `.env` by hand.
- **In Polish and English:** the app and the scripts follow the system language, and you can switch it in the settings or with `--lang pl` and `--lang en`.
- **Ready for the 2026 Spotify API:** since March 2026, apps in Development Mode save songs through `PUT /me/library`. The app and both scripts use it and fall back to `PUT /me/tracks`.

## Getting started

You need Python 3.11 or newer and your own app in the Spotify dashboard.

### Install

```bash
git clone https://github.com/pi0trdotsys/Spotify-Playlist-Import.git
cd Spotify-Playlist-Import
pip install -r requirements.txt
```

### Export the songs from the old account

1. Open [exportify.net](https://exportify.net/) and log in with your **old** account.
2. Download **Liked Songs** as CSV.
3. Save it in the project folder as `Liked_Songs.csv`, replacing the file that is already there.

> [!IMPORTANT]
> The `Liked_Songs.csv` in this repository is only an example. The app and the scripts read it by default, so if you do not replace it, you will import someone else's songs.

### Create a Spotify app

1. Open the [Spotify dashboard](https://developer.spotify.com/dashboard/create) and fill in the form. The name and description can be anything.
2. In **Redirect URIs** enter exactly `http://127.0.0.1:8888/callback`.
3. Under **APIs used** check only **Web API**. Web Playback SDK, Android, iOS and Ads API are not needed.
4. Save, open the app settings and copy the **Client ID** and **Client Secret**.
5. Add your **new** account under **User Management**. In Development Mode the owner of the app also needs Spotify Premium.

### Import with the desktop app

```bash
python spotify_import_gui.py            # real import
python spotify_import_gui.py --demo     # walkthrough without login or account changes
```

1. Open **Settings** and paste the Client ID and Client Secret.
2. Click **Connect** and log in with the **new** account in the browser.
3. Check the account name and click **Import**.

### Import with the script

Copy the example file and fill in your credentials:

```bash
cp env.example .env
```

```env
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
CSV_FILE=Liked_Songs.csv
RELIKED_LANG=auto
```

`RELIKED_LANG` is the language: `auto` (same as the system), `pl` or `en`. The settings window of the desktop app saves it here too.

Then run:

```bash
python3 spotify_import_with_credentials.py
```

On the first run a browser window asks you to authorize the app. After logging in you end up at `http://127.0.0.1:8888/callback`, which is expected. The script shows the account name and the number of new songs, and asks you to confirm both (type `yes`).

The script alone needs fewer packages: `pip install spotipy pandas python-dotenv`. There is also `spotify_import.py`, the same script with the credentials typed at the top of the file instead of `.env`.

## Troubleshooting

- **`SpotifyOauthError: invalid_client`:** spotipy keeps the login token in a `.cache` file, and the refresh fails when the token has expired or the app credentials have changed. The desktop app then simply asks you to log in again. For the script, delete the file and run it once more:

  ```bash
  rm -f .cache && python3 spotify_import_with_credentials.py
  ```

- **The browser does not open:** copy the URL printed in the terminal and paste it into the browser. In the desktop app click **Open again**.
- **The browser remembers the old account:** click **Not you?** on the Spotify page and log in with the new one.
- **Error 403:** add the new account under **User Management** and check that the owner of the app has Premium.
- **Port 8888 is in use:** close the other import window or the script running in a terminal, then try again.

## Privacy

- The app and the scripts connect only to Spotify: to log you in, check which songs you already like and add the missing ones.
- The Client ID, Client Secret and login token stay on your computer, as plain text in `.env` and `.cache`. Both files are in `.gitignore`. Never push them to GitHub.
- Exportify is a separate website and not part of this project.

## Tech stack

- Python and Tkinter (desktop app)
- [spotipy](https://github.com/spotipy-dev/spotipy) and python-dotenv
- pandas (scripts), Pillow (graphics in the desktop app), tkinterdnd2 (optional drag and drop)

## Development

```bash
pip install pytest
pytest -q
```

The tests cover reading the CSV, the import order, plural forms and both languages: a text missing in one of them fails the tests. GitHub Actions runs them on every pull request, together with a syntax check (`python -m compileall`).

| Path | What it is |
|---|---|
| `spotify_import_gui.py`, `reliked/` | desktop app |
| `spotify_import_with_credentials.py` | script that reads the credentials from `.env` |
| `spotify_import.py` | script with the credentials typed in the file |
| `reliked/i18n.py` | all texts in Polish and English |
| `tests/` | tests |

## Project status

Active. Known limitations:

- Only liked songs are moved. Playlists, albums and followed artists are not.
- Local files cannot be liked through the Spotify API. The desktop app skips them, but the scripts send every row, so delete rows with `spotify:local:` from the CSV first.
- The desktop app takes its icons from Windows system fonts, so on macOS and Linux they may be missing.

## License

MIT, see [LICENSE](LICENSE).
