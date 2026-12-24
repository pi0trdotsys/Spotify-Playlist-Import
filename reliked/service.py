"""Połączenie ze Spotify (spotipy), konfiguracja .env i tryb demo bez sieci.

Metody serwisów blokują — aplikacja wywołuje je w wątkach roboczych.
"""

import html
import os
import secrets
import time
import webbrowser
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .i18n import CHOICES, Text, language, tr

try:
    import spotipy
    from spotipy.cache_handler import CacheFileHandler
    from spotipy.exceptions import SpotifyException
    from spotipy.oauth2 import SpotifyOAuth, SpotifyOauthError
except ImportError:
    spotipy = None

try:
    from dotenv import dotenv_values, set_key
except ImportError:
    dotenv_values = set_key = None

try:
    from requests.exceptions import ConnectionError as NetworkError, Timeout as NetworkTimeout
except ImportError:
    NetworkError = NetworkTimeout = OSError

SCOPE = "user-library-modify user-library-read"
DEFAULT_REDIRECT = "http://127.0.0.1:8888/callback"
BATCH_SIZE = 40          # limit PUT /me/library
AUTH_TIMEOUT = 300       # sekundy na dokończenie logowania w przeglądarce

MISSING = [name for name, module in (("spotipy", spotipy), ("python-dotenv", dotenv_values)) if module is None]

ENV_KEYS = {
    "client_id": "SPOTIFY_CLIENT_ID",
    "client_secret": "SPOTIFY_CLIENT_SECRET",
    "redirect_uri": "SPOTIFY_REDIRECT_URI",
    "csv_file": "CSV_FILE",
    "language": "RELIKED_LANG",
}


class ServiceError(Exception):
    """Błąd z gotowym komunikatem dla użytkownika."""


class Cancelled(Exception):
    """Użytkownik przerwał operację."""


class NoSession(Exception):
    """Brak zapamiętanej sesji — potrzebne logowanie w przeglądarce."""


@dataclass
class Config:
    client_id: str = ""
    client_secret: str = ""
    redirect_uri: str = DEFAULT_REDIRECT
    csv_file: str = "Liked_Songs.csv"
    language: str = "auto"   # auto | pl | en

    @property
    def complete(self):
        return bool(self.client_id and self.client_secret)


def load_config(env_path):
    """Wartości z .env mają pierwszeństwo — to je edytuje okno ustawień."""
    file_values = dotenv_values(env_path) if dotenv_values and Path(env_path).exists() else {}
    defaults = Config()

    def get(attr):
        key = ENV_KEYS[attr]
        return (file_values.get(key) or os.environ.get(key) or getattr(defaults, attr)).strip()

    config = Config(**{attr: get(attr) for attr in ENV_KEYS})
    if config.language not in CHOICES:
        config.language = "auto"
    return config


def save_config(env_path, config, attrs=tuple(ENV_KEYS)):
    if set_key is None:
        raise ServiceError(Text("need_dotenv"))
    env_path = Path(env_path)
    env_path.touch(exist_ok=True)
    for attr in attrs:
        set_key(str(env_path), ENV_KEYS[attr], getattr(config, attr), quote_mode="never")


# --- Odbiór kodu autoryzacji z przeglądarki --------------------------------

PAGE = """<!doctype html><html lang="{lang}"><meta charset="utf-8"><title>re:liked</title>
<body style="margin:0;min-height:100vh;display:grid;place-items:center;background:#08100C;color:#E9F3ED;font-family:'Segoe UI',system-ui,sans-serif">
<div style="text-align:center;padding:24px"><div style="width:64px;height:64px;border-radius:50%;margin:0 auto 22px;background:{color};box-shadow:0 0 70px {color}88"></div>
<h1 style="font-size:24px;font-weight:600;margin:0 0 8px">{title}</h1><p style="margin:0;color:#7F978A">{text}</p></div></body></html>"""


class _CallbackServer(HTTPServer):
    # Na Windows SO_REUSEADDR pozwoliłby dwóm procesom słuchać na tym samym porcie.
    allow_reuse_address = False

    def __init__(self, address, callback_path):
        super().__init__(address, _CallbackHandler)
        self.callback_path = callback_path.rstrip("/") or "/"
        self.result = None
        self.timeout = 0.25


class _CallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if (url.path.rstrip("/") or "/") != self.server.callback_path:
            self.send_error(404)
            return
        params = {key: values[0] for key, values in parse_qs(url.query).items()}
        self.server.result = params
        ok = "code" in params
        page = PAGE.format(
            lang=language(),
            color="#1ED760" if ok else "#FF6B6B",
            title=tr("page_ok" if ok else "page_error"),
            text=tr("page_ok_text") if ok
            else html.escape(tr("page_error_text", error=params.get("error") or tr("page_unknown_error"))),
        ).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, *args):
        pass


# --- Prawdziwe Spotify ------------------------------------------------------

class SpotifyService:
    demo = False
    pause = 1.0   # przerwa między paczkami: każda dostaje inny znacznik czasu → zachowana kolejność

    def __init__(self, config, cache_path):
        self.config = config
        self.cache_path = Path(cache_path)
        self.sp = None
        self._library_endpoint = None   # None = nie wiadomo jeszcze, czy działa PUT /me/library

    def _auth_manager(self):
        return SpotifyOAuth(
            client_id=self.config.client_id,
            client_secret=self.config.client_secret,
            redirect_uri=self.config.redirect_uri,
            scope=SCOPE,
            cache_handler=CacheFileHandler(cache_path=str(self.cache_path)),
            show_dialog=True,      # pozwala wybrać właściwe (nowe) konto
            open_browser=False,
        )

    def connect(self, cancel, on_url, interactive=True):
        if spotipy is None:
            raise ServiceError(Text("need_spotipy"))
        auth = self._auth_manager()
        token = None
        cached = auth.cache_handler.get_cached_token()
        if cached:
            try:
                token = auth.validate_token(cached)
            except SpotifyOauthError:
                self.forget()   # np. invalid_client po zmianie danych aplikacji — zaloguj od nowa
        if not token:
            if not interactive:
                raise NoSession()
            code = self._authorize(auth, cancel, on_url)
            auth.get_access_token(code, as_dict=False, check_cache=False)
        self.sp = spotipy.Spotify(auth_manager=auth, requests_timeout=20)
        me = self.sp.current_user()
        return {"name": me.get("display_name") or me.get("id", "?"), "id": me.get("id", "")}

    def _authorize(self, auth, cancel, on_url):
        redirect = urlparse(self.config.redirect_uri)
        if redirect.scheme != "http" or redirect.hostname not in ("127.0.0.1", "localhost") or not redirect.port:
            raise ServiceError(Text("bad_redirect_connect"))
        try:
            server = _CallbackServer((redirect.hostname, redirect.port), redirect.path or "/")
        except OSError:
            raise ServiceError(Text("port_busy", port=redirect.port)) from None
        state = secrets.token_urlsafe(16)
        url = auth.get_authorize_url(state=state)
        try:
            on_url(url)
            webbrowser.open(url)
            deadline = time.monotonic() + AUTH_TIMEOUT
            while server.result is None:
                if cancel.is_set():
                    raise Cancelled()
                if time.monotonic() > deadline:
                    raise ServiceError(Text("login_timeout"))
                server.handle_request()
        finally:
            server.server_close()
        params = server.result
        if "error" in params:
            if params["error"] == "access_denied":
                raise ServiceError(Text("access_denied"))
            raise ServiceError(Text("login_rejected", error=params["error"]))
        if params.get("state") != state:
            raise ServiceError(Text("bad_state"))
        return params["code"]

    def forget(self):
        """Zapomina sesję (usuwa .cache), żeby można było zalogować się innym kontem."""
        self.sp = None
        try:
            self.cache_path.unlink()
        except FileNotFoundError:
            pass

    def fetch_liked(self, cancel, on_progress, candidates):
        liked = set()
        page = self.sp.current_user_saved_tracks(limit=50)
        while page:
            for item in page.get("items", []):
                uri = (item.get("track") or {}).get("uri")
                if uri:
                    liked.add(uri)
            on_progress(len(liked))
            if cancel.is_set():
                raise Cancelled()
            page = self.sp.next(page) if page.get("next") else None
        return liked

    def add_tracks(self, tracks):
        uris = [t.uri for t in tracks]
        # Od 2026 aplikacje w trybie Development zapisują przez PUT /me/library;
        # gdyby ten endpoint był niedostępny, wracamy do PUT /me/tracks.
        if self._library_endpoint is not False:
            try:
                self.sp._put("me/library", uris=",".join(uris))
                self._library_endpoint = True
                return
            except SpotifyException as exc:
                if self._library_endpoint or exc.http_status not in (400, 403, 404, 405):
                    raise
                self._library_endpoint = False
        self.sp.current_user_saved_tracks_add(tracks=uris)


# --- Tryb demo --------------------------------------------------------------

class DemoService:
    """Udaje Spotify: nic nie wysyła, pozwala obejrzeć cały przepływ."""

    demo = True
    pause = 0.05

    def connect(self, cancel, on_url, interactive=True):
        if not interactive:
            raise NoSession()
        on_url(None)
        for _ in range(16):
            if cancel.is_set():
                raise Cancelled()
            time.sleep(0.1)
        return {"name": Text("demo_account"), "id": "demo"}

    def forget(self):
        pass

    def fetch_liked(self, cancel, on_progress, candidates):
        liked = {t.uri for i, t in enumerate(candidates) if i % 37 == 5}
        for n in range(0, len(liked) + 1, 8):
            if cancel.is_set():
                raise Cancelled()
            on_progress(n)
            time.sleep(0.05)
        return liked

    def add_tracks(self, tracks):
        time.sleep(0.12)


# --- Komunikaty błędów ------------------------------------------------------

def is_fatal(exc):
    """Błędy, przy których nie ma sensu ponawiać kolejnych paczek."""
    if isinstance(exc, (ServiceError, Cancelled)):
        return True
    if spotipy is not None:
        if isinstance(exc, SpotifyOauthError):
            return True
        if isinstance(exc, SpotifyException) and exc.http_status in (401, 403):
            return True
    return False


def describe_error(exc):
    """Komunikat dla użytkownika jako Text, więc po zmianie języka też jest zrozumiały."""
    if isinstance(exc, ServiceError):
        return exc.args[0]
    if spotipy is not None:
        if isinstance(exc, SpotifyOauthError):
            if "invalid_client" in str(exc):
                return Text("invalid_client")
            return Text("auth_error", error=getattr(exc, "error_description", None) or exc)
        if isinstance(exc, SpotifyException):
            if exc.http_status == 401:
                return Text("session_expired")
            if exc.http_status == 403:
                return Text("forbidden")
            if exc.http_status == 429:
                return Text("rate_limited")
            return Text("spotify_error", status=exc.http_status, error=exc.msg)
    if isinstance(exc, (NetworkError, NetworkTimeout)):
        return Text("offline")
    return Text("unexpected", error=exc)
