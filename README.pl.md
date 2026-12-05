# Spotify Playlist Import (re:liked)

**Move your Spotify library to a new account automatically · Automatyczne przenoszenie biblioteki Spotify na nowe konto**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![License](https://img.shields.io/github/license/pi0trdotsys/Spotify-Playlist-Import)](LICENSE)
[![CI](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/language-Python-3776AB)

Przydatne przy zmianie konta Spotify - automatycznie przenosi polubione utwory.

![Aplikacja re:liked w trakcie importu polubionych utworów (tryb demo)](docs/reliked.png)

## Funkcje

- Przenosi polubione utwory na nowe konto Spotify z eksportu CSV (skrypt lub aplikacja okienkowa).
- Aplikacja okienkowa (re:liked): ciemna aplikacja w Tkinter robi to samo co skrypt, ale bez terminala.
  - Podgląd CSV z wyszukiwarką.
  - Logowanie do Spotify w przeglądarce.
  - Nazwa konta docelowego widoczna przed importem.
  - Pomijanie już polubionych utworów.
  - Pasek postępu na żywo i ponawianie nieudanych paczek.
  - Tryb demo (`--demo`) - pokaz bez logowania i bez zmian na koncie.
  - Przeciąganie pliku CSV do okna działa, gdy zainstalowany jest `tkinterdnd2`.
- Client ID i Client Secret można wpisać w **Ustawieniach** (zapisują się w `.env`).
- Od marca 2026 aplikacje Spotify w trybie Development zapisują utwory przez `PUT /me/library`; korzystają z niego zarówno skrypty, jak i aplikacja okienkowa, a w razie potrzeby wracają do `PUT /me/tracks`.

## Technologie

- Python, Tkinter (aplikacja okienkowa)
- [spotipy](https://github.com/spotipy-dev/spotipy), python-dotenv
- pandas (skrypty CLI), Pillow (grafika aplikacji okienkowej), tkinterdnd2 (opcjonalnie - przeciąganie plików)
- CI w GitHub Actions (sprawdzenie składni `python -m compileall`)

## Szybki start

Jak to działa:

1. Eksportujesz polubione utwory ze starego konta do CSV.
2. Uruchamiasz skrypt (lub aplikację okienkową) na nowym koncie.
3. Wszystkie utwory trafiają do polubionych.

### Aplikacja okienkowa

```bash
pip install -r requirements.txt
python spotify_import_gui.py            # prawdziwy import
python spotify_import_gui.py --demo     # pokaz bez logowania i bez zmian na koncie
```

> W trybie Development właściciel aplikacji potrzebuje Premium, a nowe konto trzeba dodać w zakładce **User Management** w panelu Spotify.

### Skrypt

**Krok 1 - Eksport z Exportify**

Wejdź na https://exportify.net/, zaloguj się starym kontem i pobierz **Liked Songs** jako CSV.
Zapisz plik jako `Liked_Songs.csv` w katalogu projektu.

**Krok 2 - Utwórz aplikację w Spotify Developer Dashboard**

1. Wejdź na https://developer.spotify.com/dashboard/create
2. Wypełnij formularz (nazwa i opis dowolne)
3. W polu **Redirect URIs** wpisz dokładnie: `http://127.0.0.1:8888/callback`
4. W sekcji **APIs used** zaznacz tylko: **Web API**
   (Web Playback SDK, Android, iOS, Ads API - **nie są potrzebne**)
5. Zapisz i wejdź w ustawienia aplikacji - skopiuj **Client ID** i **Client Secret**

**Krok 3 - Konfiguracja `.env`**

Skopiuj plik przykładowy i uzupełnij swoje dane:

```bash
cp env.example .env
```

Edytuj `.env`:

```env
SPOTIFY_CLIENT_ID=tutaj_wklej_client_id
SPOTIFY_CLIENT_SECRET=tutaj_wklej_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
CSV_FILE=Liked_Songs.csv
```

**Krok 4 - Instalacja zależności**

```bash
pip install spotipy pandas python-dotenv
```

**Krok 5 - Uruchomienie**

```bash
python3 spotify_import_with_credentials.py
```

Przy pierwszym uruchomieniu otworzy się przeglądarka z prośbą o autoryzację.
Po zalogowaniu zostaniesz przekierowany na `http://127.0.0.1:8888/callback` - to normalne.

## Status projektu

Aktywny (Active)

## Licencja

MIT - zobacz [LICENSE](LICENSE).

## Rozwiązywanie problemów

### `SpotifyOauthError: invalid_client`

Spotipy cache'uje token w pliku `.cache`. Jeśli token wygasł lub dane aplikacji się zmieniły, odświeżenie nie działa.

**Rozwiązanie:** usuń cache i uruchom ponownie:

```bash
rm -f .cache && python3 spotify_import_with_credentials.py
```

Zostaniesz poproszony o ponowne zalogowanie przez przeglądarkę.

### Przeglądarka się nie otwiera

Skopiuj URL wypisany w terminalu i wklej go ręcznie do przeglądarki.

## .gitignore

Upewnij się, że `.env` i `.cache` są w `.gitignore` - nie wrzucaj credentiali na GitHub:

```
.env
.cache
```
