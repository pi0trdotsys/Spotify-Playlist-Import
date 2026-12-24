"""Teksty re:liked po polsku i angielsku, wybór języka i odmiana przez liczby.

Domyślnie decyduje język systemu: polski dla polskiego, angielski dla każdego innego.
Oba słowniki mają te same klucze i parametry — pilnuje tego tests/test_i18n.py.
"""

import argparse
import os
import sys

TEXTS = {
    "pl": {
        # Okno
        "window_title": "re:liked — import polubionych utworów Spotify",
        "settings": "Ustawienia",
        "help": "Instrukcja",
        "slogan": "Nowe konto. Ta sama muzyka.",
        "slogan_sub": "Przenieś polubione utwory ze starego konta na nowe — bez ręcznego klikania.",
        "step_file": "Wgraj plik CSV",
        "step_account": "Połącz konto",
        "step_import": "Importuj utwory",
        "motto": "Muzyka idzie z Tobą.",
        "footer_demo": "Tryb demo · bez logowania i bez zmian na koncie Spotify",
        "footer_connected": "Spotify Web API · połączono",
        "footer_disconnected": "Spotify Web API · niepołączono",
        "safety": "Tylko dodajemy — nic nie znika z żadnego konta. Dane logowania zostają na tym komputerze.",
        "cancel": "Anuluj",
        "cancelling": "Przerywam…",
        # Plik
        "collection": "Twoja kolekcja",
        "open_exportify": "Otwórz Exportify ↗",
        "need_fresh_export": "Potrzebujesz świeżego eksportu?",
        "no_file_yet": "Nie masz jeszcze pliku?",
        "duplicates_skipped": "Pominięto {rows}.",
        "file_details": "{songs} do importu · {hours}",
        "local_skipped": "{n} lokalnych pominiętych",
        "change": "Zmień",
        "drop_now": "Upuść plik, aby go wczytać",
        "drop_now_sub": "Plik CSV z Exportify",
        "drop_here": "Przeciągnij tutaj plik CSV",
        "pick_file": "Wybierz plik CSV z Exportify",
        "pick_file_sub": "Eksport polubionych utworów z exportify.net",
        "choose_file": "Wybierz plik",
        "file_dialog": "Wybierz eksport z Exportify",
        "csv_files": "Pliki CSV",
        "all_files": "Wszystkie pliki",
        "csv_wrong_format": "Wybierz plik w formacie CSV.",
        "csv_no_uri_column": "Nie znaleziono kolumny z URI utworów. Czy to na pewno eksport z Exportify?",
        "csv_not_found": "Nie znaleziono pliku: {name}",
        "csv_unreadable": "Nie udało się odczytać pliku CSV ({error}).",
        "csv_empty": "Plik nie zawiera żadnych utworów.",
        # Konto
        "target_account": "Konto docelowe",
        "missing_libraries": "Brakuje bibliotek Pythona",
        "missing_libraries_sub": "Zainstaluj: pip install -r requirements.txt ({names})",
        "configure": "Skonfiguruj aplikację Spotify",
        "configure_sub": "Wpisz Client ID i Client Secret z Developer Dashboard.",
        "restoring": "Przywracam zapisaną sesję…",
        "restoring_sub": "Sprawdzam token w pliku .cache.",
        "waiting_login": "Czekam na logowanie…",
        "waiting_login_demo": "Symulacja logowania w trybie demo.",
        "waiting_login_sub": "Dokończ logowanie w przeglądarce i wybierz NOWE konto.",
        "demo_account": "Konto demo",
        "demo_account_sub": "Tryb demo · nic nie trafi na prawdziwe konto",
        "connected_as": "Połączono · @{id}",
        "disconnect": "Odłącz",
        "new_account": "Twoje nowe konto Spotify",
        "new_account_sub": "Tutaj trafią polubione utwory.",
        "connect": "Połącz",
        "open_again": "Otwórz ponownie ↗",
        # Import
        "import_liked": "Importuj polubione utwory",
        "import_songs": "Importuj {songs}",
        "checking": "Sprawdzam polubione na nowym koncie…",
        "importing": "Importowanie… {percent}%",
        "start_over": "Rozpocznij od nowa",
        "checking_status": "Sprawdzam, co już jest polubione na nowym koncie",
        "checking_found": "znaleziono {n}",
        "progress_added": "{added} / {todo} dodanych",
        "progress_skipped": "{n} już polubionych",
        "this_account": "nowym koncie",
        "done_title": "Gotowe! Dodano {songs}.",
        "done_sub": "Trafiły do polubionych na koncie {name}.",
        "done_skipped": ("{n} było tam już wcześniej.",) * 3,
        "nothing_title": "Wszystkie utwory są już polubione.",
        "nothing_sub": "Na koncie {name} nie trzeba nic dodawać.",
        "partial_title": "Dodano {added} z {todo} utworów.",
        "partial_sub": "{n} nie udało się dodać.",
        "retry_missing": "Ponów brakujące",
        "cancelled_title": "Import przerwany.",
        "cancelled_sub": "Dodano {added} z {todo}. Wznowienie pominie utwory, które już są na koncie.",
        "resume": "Wznów",
        "stopped_title": "Import zatrzymany.",
        "unknown_error": "Nieznany błąd.",
        "try_again": "Spróbuj ponownie",
        "quit_title": "Przerwać import?",
        "quit_text": "Utwory dodane do tej pory zostaną na koncie. Resztę możesz dodać później — "
                     "już polubione zostaną wtedy pominięte.",
        "quit_confirm": "Przerwij i zamknij",
        "back": "Wróć",
        # Lista utworów
        "liked_songs": "Polubione utwory",
        "no_file": "brak pliku",
        "from_file": "z pliku",
        "upload_to_preview": "Wgraj CSV, aby zobaczyć podgląd",
        "music": "muzyki",
        "search": "Szukaj utworu, wykonawcy lub albumu",
        "stays": "Twoja muzyka zostaje na starym koncie.",
        "double_click": "dwuklik → otwórz w Spotify",
        "list_header": "TYTUŁ / WYKONAWCA",
        "untitled": "Bez tytułu",
        "unknown_artist": "Nieznany wykonawca",
        "no_results": "Brak wyników",
        "no_results_sub": "Nic nie pasuje do „{query}”.",
        "empty_title": "Tu pojawi się Twoja kolekcja",
        "empty_sub": "Wgraj plik CSV z Exportify, żeby zobaczyć podgląd utworów.",
        # Liczba mnoga: 1 utwór, 2 utwory, 5 utworów
        "n_songs": ("{n} utwór", "{n} utwory", "{n} utworów"),
        "n_rows": ("{n} powtórzony wiersz", "{n} powtórzone wiersze", "{n} powtórzonych wierszy"),
        "n_errors": ("{n} błąd", "{n} błędy", "{n} błędów"),
        "songs": ("utwór", "utwory", "utworów"),
        "artists": ("wykonawca", "wykonawców", "wykonawców"),
        "added": ("dodany", "dodane", "dodanych"),
        "already_liked": ("już polubiony", "już polubione", "już polubionych"),
        "errors": ("błąd", "błędy", "błędów"),
        # Ustawienia
        "settings_title": "Ustawienia Spotify",
        "app_heading": "Aplikacja Spotify",
        "app_heading_sub": "Dane z Spotify Developer Dashboard",
        "app_text": "Utwórz aplikację (zaznacz Web API) i dodaj w niej Redirect URI dokładnie taki jak niżej. "
                    "Potem wklej tutaj Client ID i Client Secret.",
        "open_dashboard": "Otwórz Developer Dashboard ↗",
        "saved_locally": "Zapisywane lokalnie w pliku .env (ignorowanym przez Git).",
        "save": "Zapisz",
        "need_credentials": "Wpisz Client ID i Client Secret.",
        "bad_redirect": "Redirect URI musi mieć postać http://127.0.0.1:<port>/callback.",
        "busy": "Poczekaj na zakończenie trwającej operacji.",
        "language": "Język",
        "language_auto": "Jak w systemie",
        # Instrukcja
        "help_heading": "Jak przenieść polubione utwory",
        "help_heading_sub": "Cztery kroki, jednorazowo",
        "help_export": "Wyeksportuj polubione",
        "help_export_text": "Na exportify.net zaloguj się STARYM kontem i pobierz „Liked Songs” jako CSV.",
        "help_app": "Utwórz aplikację Spotify",
        "help_app_text": "W Developer Dashboard utwórz aplikację z Web API i Redirect URI "
                         "http://127.0.0.1:8888/callback. W trybie Development dodaj NOWE konto w zakładce "
                         "User Management — właściciel aplikacji musi mieć Premium.",
        "help_credentials": "Wpisz dane aplikacji",
        "help_credentials_text": "Wklej Client ID i Client Secret w Ustawieniach — zapiszą się w pliku .env.",
        "help_open_settings": "Otwórz ustawienia",
        "help_import": "Połącz i importuj",
        "help_import_text": "Wybierz plik CSV, połącz NOWE konto (jeśli przeglądarka pamięta stare, kliknij "
                            "„To nie Ty?”) i kliknij Importuj. Utwory polubione wcześniej zostaną pominięte.",
        "close": "Zamknij",
        # Strona po zalogowaniu w przeglądarce
        "page_ok": "Połączono z re:liked",
        "page_ok_text": "Możesz zamknąć tę kartę i wrócić do aplikacji.",
        "page_error": "Autoryzacja przerwana",
        "page_error_text": "Spotify zwróciło: {error}. Wróć do aplikacji.",
        "page_unknown_error": "nieznany błąd",
        # Błędy połączenia
        "need_dotenv": "Zapis ustawień wymaga pakietu python-dotenv (pip install -r requirements.txt).",
        "need_spotipy": "Brakuje pakietu spotipy (pip install -r requirements.txt).",
        "bad_redirect_connect": "Redirect URI musi mieć postać http://127.0.0.1:<port>/callback "
                                "— dokładnie taką jak w Spotify Developer Dashboard.",
        "port_busy": "Port {port} jest zajęty. Zamknij inne okno importu "
                     "(np. skrypt w terminalu) i spróbuj ponownie.",
        "login_timeout": "Logowanie nie zostało dokończone w ciągu 5 minut. Spróbuj ponownie.",
        "access_denied": "Nie udzielono zgody w Spotify. Kliknij „Połącz”, aby spróbować ponownie.",
        "login_rejected": "Spotify odrzuciło logowanie ({error}).",
        "bad_state": "Odpowiedź Spotify ma niezgodny parametr state — przerwano ze względów bezpieczeństwa.",
        "invalid_client": "Spotify odrzuciło Client ID lub Client Secret. Sprawdź je w Ustawieniach.",
        "auth_error": "Błąd autoryzacji Spotify: {error}",
        "session_expired": "Sesja Spotify wygasła. Odłącz konto i połącz je ponownie.",
        "forbidden": "Spotify odmówiło dostępu (403). W trybie Development dodaj nowe konto w zakładce "
                     "User Management aplikacji i upewnij się, że właściciel aplikacji ma Premium.",
        "rate_limited": "Spotify chwilowo ogranicza liczbę zapytań (429). Odczekaj minutę i spróbuj ponownie.",
        "spotify_error": "Spotify zwróciło błąd {status}: {error}",
        "offline": "Brak połączenia ze Spotify. Sprawdź internet i spróbuj ponownie.",
        "unexpected": "Nieoczekiwany błąd: {error}",
        # Wiersz poleceń
        "arg_csv": "plik CSV z Exportify (domyślnie CSV_FILE z .env)",
        "arg_demo": "tryb demo: bez logowania i bez zmian na koncie",
        "arg_lang": "język: pl lub en (domyślnie jak w systemie)",
        "cli_file_missing": "❌ Nie znaleziono pliku: {path}",
        "cli_no_uri": "❌ Nie znaleziono kolumny URI.",
        "cli_columns": "   Kolumny: {columns}",
        "cli_loaded": "✅ Wczytano {n} utworów.",
        "cli_checking": "🔍 Sprawdzam już polubione...",
        "cli_already": "   Już polubionych: {n}",
        "cli_error": "⚠️  Błąd: {error}",
        "cli_added": "✅ Dodano {added}/{total} utworów!",
        "cli_no_credentials": "❌ Brak SPOTIFY_CLIENT_ID lub SPOTIFY_CLIENT_SECRET w pliku .env",
        "cli_logged_in": "👤 Zalogowano: {name}",
        "cli_right_account": "Czy to poprawne konto docelowe? (tak/nie): ",
        "cli_todo": "📋 Do dodania: {n} utworów",
        "cli_nothing": "ℹ️  Nic do dodania.",
        "cli_confirm": "Dodać {n} utworów? (tak/nie): ",
    },
    "en": {
        "window_title": "re:liked — Spotify liked songs importer",
        "settings": "Settings",
        "help": "How it works",
        "slogan": "New account. Same music.",
        "slogan_sub": "Move your liked songs from the old account to the new one — no clicking hearts by hand.",
        "step_file": "Add the CSV file",
        "step_account": "Connect the account",
        "step_import": "Import the songs",
        "motto": "Your music comes with you.",
        "footer_demo": "Demo mode · no login, no changes to any Spotify account",
        "footer_connected": "Spotify Web API · connected",
        "footer_disconnected": "Spotify Web API · not connected",
        "safety": "We only add — nothing is removed. Your login stays on this computer.",
        "cancel": "Cancel",
        "cancelling": "Stopping…",
        "collection": "Your collection",
        "open_exportify": "Open Exportify ↗",
        "need_fresh_export": "Need a fresh export?",
        "no_file_yet": "No file yet?",
        "duplicates_skipped": "Skipped {rows}.",
        "file_details": "{songs} to import · {hours}",
        "local_skipped": "{n} local skipped",
        "change": "Change",
        "drop_now": "Drop the file to load it",
        "drop_now_sub": "CSV file from Exportify",
        "drop_here": "Drag your CSV file here",
        "pick_file": "Choose the CSV file from Exportify",
        "pick_file_sub": "Your liked songs, exported at exportify.net",
        "choose_file": "Choose file",
        "file_dialog": "Choose the Exportify export",
        "csv_files": "CSV files",
        "all_files": "All files",
        "csv_wrong_format": "Choose a CSV file.",
        "csv_no_uri_column": "There is no column with track URIs. Is this really an Exportify export?",
        "csv_not_found": "File not found: {name}",
        "csv_unreadable": "Could not read the CSV file ({error}).",
        "csv_empty": "There are no songs in this file.",
        "target_account": "Target account",
        "missing_libraries": "Python libraries are missing",
        "missing_libraries_sub": "Install them: pip install -r requirements.txt ({names})",
        "configure": "Set up your Spotify app",
        "configure_sub": "Enter the Client ID and Client Secret from the dashboard.",
        "restoring": "Restoring your session…",
        "restoring_sub": "Checking the token in the .cache file.",
        "waiting_login": "Waiting for you to log in…",
        "waiting_login_demo": "Pretending to log in (demo mode).",
        "waiting_login_sub": "Finish in the browser and pick your NEW account.",
        "demo_account": "Demo account",
        "demo_account_sub": "Demo mode · nothing reaches a real account",
        "connected_as": "Connected · @{id}",
        "disconnect": "Disconnect",
        "new_account": "Your new Spotify account",
        "new_account_sub": "Your liked songs will land here.",
        "connect": "Connect",
        "open_again": "Open again ↗",
        "import_liked": "Import liked songs",
        "import_songs": "Import {songs}",
        "checking": "Checking what the new account already likes…",
        "importing": "Importing… {percent}%",
        "start_over": "Start over",
        "checking_status": "Checking what the new account already likes",
        "checking_found": "{n} found",
        "progress_added": "{added} / {todo} added",
        "progress_skipped": "{n} already liked",
        "this_account": "the new account",
        "done_title": "Done! Added {songs}.",
        "done_sub": "They are now in Liked Songs on {name}.",
        "done_skipped": ("{n} was already there.", "{n} were already there."),
        "nothing_title": "Every song is already liked.",
        "nothing_sub": "There is nothing to add on {name}.",
        "partial_title": "Added {added} of {todo} songs.",
        "partial_sub": "{n} could not be added.",
        "retry_missing": "Retry the rest",
        "cancelled_title": "Import cancelled.",
        "cancelled_sub": "Added {added} of {todo}. Resuming skips the songs that are already there.",
        "resume": "Resume",
        "stopped_title": "Import stopped.",
        "unknown_error": "Unknown error.",
        "try_again": "Try again",
        "quit_title": "Stop the import?",
        "quit_text": "The songs added so far stay on the account. You can add the rest later — "
                     "the ones you already like will be skipped.",
        "quit_confirm": "Stop and close",
        "back": "Go back",
        "liked_songs": "Liked songs",
        "no_file": "no file",
        "from_file": "from file",
        "upload_to_preview": "Add a CSV to see the preview",
        "music": "of music",
        "search": "Search for a song, artist or album",
        "stays": "Your music stays on the old account.",
        "double_click": "double-click → open in Spotify",
        "list_header": "TITLE / ARTIST",
        "untitled": "Untitled",
        "unknown_artist": "Unknown artist",
        "no_results": "No results",
        "no_results_sub": "Nothing matches “{query}”.",
        "empty_title": "Your collection will show up here",
        "empty_sub": "Add the CSV file from Exportify to preview your songs.",
        "n_songs": ("{n} song", "{n} songs"),
        "n_rows": ("{n} repeated row", "{n} repeated rows"),
        "n_errors": ("{n} error", "{n} errors"),
        "songs": ("song", "songs"),
        "artists": ("artist", "artists"),
        "added": ("added", "added"),
        "already_liked": ("already liked", "already liked"),
        "errors": ("error", "errors"),
        "settings_title": "Spotify settings",
        "app_heading": "Spotify app",
        "app_heading_sub": "Details from the Spotify Developer Dashboard",
        "app_text": "Create an app (tick Web API) and add a Redirect URI exactly like the one below. "
                    "Then paste the Client ID and Client Secret here.",
        "open_dashboard": "Open Developer Dashboard ↗",
        "saved_locally": "Saved on this computer in the .env file (ignored by Git).",
        "save": "Save",
        "need_credentials": "Enter the Client ID and Client Secret.",
        "bad_redirect": "The Redirect URI must look like http://127.0.0.1:<port>/callback.",
        "busy": "Wait until the current operation finishes.",
        "language": "Language",
        "language_auto": "System default",
        "help_heading": "How to move your liked songs",
        "help_heading_sub": "Four steps, just once",
        "help_export": "Export your liked songs",
        "help_export_text": "Log in to exportify.net with your OLD account and download “Liked Songs” as CSV.",
        "help_app": "Create a Spotify app",
        "help_app_text": "In the Developer Dashboard create an app with Web API and the Redirect URI "
                         "http://127.0.0.1:8888/callback. In Development Mode add the NEW account under "
                         "User Management — the owner of the app needs Premium.",
        "help_credentials": "Enter the app details",
        "help_credentials_text": "Paste the Client ID and Client Secret in Settings — they are saved in the .env file.",
        "help_open_settings": "Open settings",
        "help_import": "Connect and import",
        "help_import_text": "Choose the CSV file, connect the NEW account (if the browser remembers the old one, "
                            "click “Not you?”) and click Import. Songs you already like are skipped.",
        "close": "Close",
        "page_ok": "Connected to re:liked",
        "page_ok_text": "You can close this tab and go back to the app.",
        "page_error": "Authorization stopped",
        "page_error_text": "Spotify returned: {error}. Go back to the app.",
        "page_unknown_error": "unknown error",
        "need_dotenv": "Saving settings needs the python-dotenv package (pip install -r requirements.txt).",
        "need_spotipy": "The spotipy package is missing (pip install -r requirements.txt).",
        "bad_redirect_connect": "The Redirect URI must look like http://127.0.0.1:<port>/callback "
                                "— exactly as in the Spotify Developer Dashboard.",
        "port_busy": "Port {port} is in use. Close the other import window "
                     "(for example a script in a terminal) and try again.",
        "login_timeout": "The login was not finished within 5 minutes. Try again.",
        "access_denied": "Spotify was not given permission. Click “Connect” to try again.",
        "login_rejected": "Spotify rejected the login ({error}).",
        "bad_state": "Spotify's answer has the wrong state parameter — stopped for safety.",
        "invalid_client": "Spotify rejected the Client ID or Client Secret. Check them in Settings.",
        "auth_error": "Spotify authorization error: {error}",
        "session_expired": "Your Spotify session has expired. Disconnect the account and connect it again.",
        "forbidden": "Spotify refused access (403). In Development Mode add the new account under "
                     "User Management in your app and check that the owner of the app has Premium.",
        "rate_limited": "Spotify is limiting requests for a moment (429). Wait a minute and try again.",
        "spotify_error": "Spotify returned error {status}: {error}",
        "offline": "No connection to Spotify. Check your internet and try again.",
        "unexpected": "Unexpected error: {error}",
        "arg_csv": "CSV file from Exportify (CSV_FILE from .env by default)",
        "arg_demo": "demo mode: no login and no changes to any account",
        "arg_lang": "language: pl or en (system language by default)",
        "cli_file_missing": "❌ File not found: {path}",
        "cli_no_uri": "❌ There is no URI column.",
        "cli_columns": "   Columns: {columns}",
        "cli_loaded": "✅ Songs loaded: {n}",
        "cli_checking": "🔍 Checking which songs are already liked...",
        "cli_already": "   Already liked: {n}",
        "cli_error": "⚠️  Error: {error}",
        "cli_added": "✅ Songs added: {added}/{total}",
        "cli_no_credentials": "❌ SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET is missing in the .env file",
        "cli_logged_in": "👤 Logged in: {name}",
        "cli_right_account": "Is this the right target account? (yes/no): ",
        "cli_todo": "📋 Songs to add: {n}",
        "cli_nothing": "ℹ️  Nothing to add.",
        "cli_confirm": "Add these songs ({n})? (yes/no): ",
    },
}

CHOICES = ("auto", "pl", "en")
_choice = "auto"


def _system():
    """Język systemu: polski dla polskiego, angielski dla każdego innego."""
    if sys.platform == "win32":
        import ctypes

        return "pl" if ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF == 0x15 else "en"
    name = next((os.environ[key] for key in ("LC_ALL", "LC_MESSAGES", "LANG") if os.environ.get(key)), "")
    return "pl" if name.lower().startswith("pl") else "en"


def choose(choice):
    """Ustawia język: „pl”, „en” albo „auto” (jak w systemie). Zwraca wybór po sprawdzeniu."""
    global _choice
    choice = (choice or "").strip().lower()
    _choice = choice if choice in CHOICES else "auto"
    return _choice


def choose_from_args(argv=None, default="auto"):
    """Język z opcji --lang albo `default`. Osobno i najpierw, bo od języka zależy też treść --help."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--lang", choices=("pl", "en"))
    args, _rest = parser.parse_known_args(argv)
    return choose(args.lang or default)


def language():
    return _system() if _choice == "auto" else _choice


def plural(n, *forms):
    """Polska odmiana ma trzy formy (1 utwór, 2 utwory, 5 utworów), angielska dwie (1 song, 2 songs)."""
    if n == 1:
        return forms[0]
    if len(forms) == 2 or (n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14)):
        return forms[1]
    return forms[-1]


def tr(key, n=None, **params):
    """Tekst w wybranym języku. `n` wybiera formę liczby mnogiej i wstawia się w miejsce {n}."""
    text = TEXTS[language()][key]
    if isinstance(text, tuple):
        text = plural(n, *text)
    return text.format(n=n, **params)


class Text:
    """Tekst tłumaczony dopiero przy wyświetleniu: komunikat, który już widać, zmienia język razem z oknem."""

    def __init__(self, key, **params):
        self.key, self.params = key, params

    def __str__(self):
        return tr(self.key, **self.params)


def number(value, digits=1):
    text = f"{value:.{digits}f}"
    return text.replace(".", ",") if language() == "pl" else text
