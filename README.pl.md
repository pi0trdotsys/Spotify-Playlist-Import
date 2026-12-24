<div align="center">

# re:liked

**Przenosi polubione utwory na nowe konto Spotify, bez ponownego klikania każdego serduszka.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/pi0trdotsys/Spotify-Playlist-Import)](https://github.com/pi0trdotsys/Spotify-Playlist-Import/releases/latest)
![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/github/license/pi0trdotsys/Spotify-Playlist-Import)](LICENSE)

[Zgłoś problem](https://github.com/pi0trdotsys/Spotify-Playlist-Import/issues)

</div>

Zmiana konta Spotify zwykle oznacza pustą listę polubionych utworów. re:liked czyta tę listę z pliku CSV wyeksportowanego ze starego konta i dodaje wszystkie utwory na nowym. Do wyboru jest aplikacja okienkowa albo skrypt w terminalu. Program tylko dodaje utwory: z żadnego konta nic nie znika.

## Zrzuty ekranu

![Okno re:liked w trakcie importu w trybie demo: po lewej plik CSV, konto docelowe i pasek postępu, po prawej lista utworów](docs/reliked.pl.png)

## Funkcje

- **Aplikacja okienkowa:** wybierasz plik CSV, łączysz nowe konto i patrzysz na postęp, bez terminala.
- **Podgląd z wyszukiwarką:** przed wysłaniem czegokolwiek widać utwory, łączny czas i liczbę wykonawców.
- **Najpierw nazwa konta docelowego:** widać ją przed importem, więc utwory nie trafią na niewłaściwe konto.
- **Bez powtórek:** utwory, które już są polubione, są pomijane, więc import można przerwać i wznowić później.
- **Zachowana kolejność:** aplikacja dodaje najstarsze utwory jako pierwsze, więc najnowsze zostają na górze listy.
- **Ponawianie nieudanych paczek:** paczka z błędem jest wysyłana jeszcze raz sama, a jeden przycisk powtarza to, czego nadal brakuje.
- **Tryb demo:** `--demo` pokazuje całą aplikację bez logowania i bez zmian na jakimkolwiek koncie.
- **Przeciąganie pliku:** plik CSV można upuścić na okno (wymaga `tkinterdnd2`, które jest w `requirements.txt`).
- **Ustawienia w aplikacji:** Client ID i Client Secret wpisujesz w oknie, zamiast ręcznie edytować `.env`.
- **Po polsku i po angielsku:** aplikacja i skrypty używają języka systemu, a zmienisz go w ustawieniach albo opcją `--lang pl` lub `--lang en`.
- **Gotowe na API Spotify z 2026 roku:** od marca 2026 aplikacje w trybie Development zapisują utwory przez `PUT /me/library`. Aplikacja i oba skrypty z tego korzystają, a w razie potrzeby wracają do `PUT /me/tracks`.

## Jak zacząć

Potrzebujesz Pythona 3.11 lub nowszego i własnej aplikacji w panelu Spotify.

### Instalacja

```bash
git clone https://github.com/pi0trdotsys/Spotify-Playlist-Import.git
cd Spotify-Playlist-Import
pip install -r requirements.txt
```

### Eksport utworów ze starego konta

1. Wejdź na [exportify.net](https://exportify.net/) i zaloguj się **starym** kontem.
2. Pobierz **Liked Songs** jako CSV.
3. Zapisz plik w katalogu projektu jako `Liked_Songs.csv`, zastępując ten, który już tam jest.

> [!IMPORTANT]
> Plik `Liked_Songs.csv` w tym repozytorium to tylko przykład. Aplikacja i skrypty czytają go domyślnie, więc bez podmiany zaimportujesz cudze utwory.

### Aplikacja w panelu Spotify

1. Wejdź do [panelu Spotify](https://developer.spotify.com/dashboard/create) i wypełnij formularz. Nazwa i opis mogą być dowolne.
2. W polu **Redirect URIs** wpisz dokładnie `http://127.0.0.1:8888/callback`.
3. W sekcji **APIs used** zaznacz tylko **Web API**. Web Playback SDK, Android, iOS i Ads API nie są potrzebne.
4. Zapisz, wejdź w ustawienia aplikacji i skopiuj **Client ID** oraz **Client Secret**.
5. Dodaj swoje **nowe** konto w zakładce **User Management**. W trybie Development właściciel aplikacji potrzebuje też Spotify Premium.

### Import w aplikacji okienkowej

```bash
python spotify_import_gui.py            # prawdziwy import
python spotify_import_gui.py --demo     # pokaz bez logowania i bez zmian na koncie
```

1. Otwórz **Ustawienia** i wklej Client ID oraz Client Secret.
2. Kliknij **Połącz** i zaloguj się w przeglądarce **nowym** kontem.
3. Sprawdź nazwę konta i kliknij **Importuj**.

### Import skryptem

Skopiuj plik przykładowy i uzupełnij swoje dane:

```bash
cp env.example .env
```

```env
SPOTIFY_CLIENT_ID=tutaj_wklej_client_id
SPOTIFY_CLIENT_SECRET=tutaj_wklej_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
CSV_FILE=Liked_Songs.csv
RELIKED_LANG=auto
```

`RELIKED_LANG` to język: `auto` (jak w systemie), `pl` albo `en`. Zapisuje go tu też okno ustawień aplikacji okienkowej.

Potem uruchom:

```bash
python3 spotify_import_with_credentials.py
```

Przy pierwszym uruchomieniu przeglądarka poprosi o zgodę dla aplikacji. Po zalogowaniu trafisz na adres `http://127.0.0.1:8888/callback` i tak ma być. Skrypt pokazuje nazwę konta oraz liczbę nowych utworów i prosi o potwierdzenie obu (wpisz `tak`).

Sam skrypt potrzebuje mniej pakietów: `pip install spotipy pandas python-dotenv`. Jest też `spotify_import.py`, czyli ten sam skrypt, ale z danymi wpisywanymi na początku pliku zamiast w `.env`.

## Rozwiązywanie problemów

- **`SpotifyOauthError: invalid_client`:** spotipy trzyma token logowania w pliku `.cache`, a odświeżenie nie działa, gdy token wygasł albo zmieniły się dane aplikacji. Aplikacja okienkowa po prostu poprosi wtedy o ponowne logowanie. Przy skrypcie usuń plik i uruchom go jeszcze raz:

  ```bash
  rm -f .cache && python3 spotify_import_with_credentials.py
  ```

- **Przeglądarka się nie otwiera:** skopiuj adres wypisany w terminalu i wklej go do przeglądarki. W aplikacji okienkowej kliknij **Otwórz ponownie**.
- **Przeglądarka pamięta stare konto:** kliknij na stronie Spotify **To nie Ty?** i zaloguj się nowym.
- **Błąd 403:** dodaj nowe konto w zakładce **User Management** i sprawdź, czy właściciel aplikacji ma Premium.
- **Port 8888 jest zajęty:** zamknij drugie okno importu albo skrypt działający w terminalu i spróbuj ponownie.

## Prywatność

- Aplikacja i skrypty łączą się tylko ze Spotify: żeby Cię zalogować, sprawdzić, co jest już polubione, i dodać brakujące utwory.
- Client ID, Client Secret i token logowania zostają na Twoim komputerze, zapisane zwykłym tekstem w plikach `.env` i `.cache`. Oba są w `.gitignore`. Nigdy nie wrzucaj ich na GitHub.
- Exportify to osobna strona, która nie jest częścią tego projektu.

## Technologie

- Python i Tkinter (aplikacja okienkowa)
- [spotipy](https://github.com/spotipy-dev/spotipy) i python-dotenv
- pandas (skrypty), Pillow (grafika aplikacji okienkowej), tkinterdnd2 (opcjonalne przeciąganie pliku)

## Dla deweloperów

```bash
pip install pytest
pytest -q
```

Testy sprawdzają czytanie CSV, kolejność importu, odmianę liczebników i oba języki: brak tekstu w jednym z nich zatrzymuje testy. GitHub Actions uruchamia je w każdym pull requeście razem ze sprawdzeniem składni (`python -m compileall`).

| Ścieżka | Co to jest |
|---|---|
| `spotify_import_gui.py`, `reliked/` | aplikacja okienkowa |
| `spotify_import_with_credentials.py` | skrypt, który czyta dane z `.env` |
| `spotify_import.py` | skrypt z danymi wpisanymi w pliku |
| `reliked/i18n.py` | wszystkie teksty po polsku i angielsku |
| `tests/` | testy |

## Status projektu

Aktywny. Znane ograniczenia:

- Przenoszone są tylko polubione utwory. Playlisty, albumy i obserwowani wykonawcy nie.
- Plików lokalnych nie da się polubić przez API Spotify. Aplikacja okienkowa je pomija, ale skrypty wysyłają każdy wiersz, więc najpierw usuń z CSV wiersze ze `spotify:local:`.
- Aplikacja okienkowa bierze ikony z czcionek systemu Windows, więc na macOS i Linuksie może ich brakować.

## Licencja

MIT, zobacz [LICENSE](LICENSE).
