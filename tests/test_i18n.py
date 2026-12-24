"""Oba języki mają komplet tekstów, a słowa, po których program coś rozpoznaje, od języka nie zależą."""

import ast
import re
import string
from pathlib import Path

import pytest

from reliked import i18n, service
from reliked.library import CsvError, format_hours, load_library

ROOT = Path(__file__).resolve().parent.parent
SOURCES = [*sorted((ROOT / "reliked").glob("*.py")), *sorted(ROOT.glob("spotify_import*.py"))]
POLISH = re.compile("[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")


@pytest.fixture(autouse=True)
def restore_language():
    yield
    i18n.choose("auto")


def forms(text):
    return text if isinstance(text, tuple) else (text,)


def params(text):
    return {name for _, name, _, _ in string.Formatter().parse(text) if name is not None}


def test_both_languages_are_complete():
    pl, en = i18n.TEXTS["pl"], i18n.TEXTS["en"]
    assert pl.keys() == en.keys()
    for key in pl:
        assert isinstance(pl[key], tuple) == isinstance(en[key], tuple), key
        if isinstance(pl[key], tuple):
            assert (len(pl[key]), len(en[key])) == (3, 2), key
        used = {frozenset(params(form)) for form in forms(pl[key]) + forms(en[key])}
        assert len(used) == 1, key
        assert all(form.strip() for form in forms(pl[key]) + forms(en[key])), key
        assert not any(POLISH.search(form) for form in forms(en[key])), key


def test_every_used_text_exists_and_no_text_is_unused():
    code = "\n".join(path.read_text(encoding="utf-8") for path in SOURCES if path.name != "i18n.py")
    used = set(re.findall(r'\b(?:tr|Text)\("(\w+)"', code))
    assert used <= i18n.TEXTS["en"].keys()
    assert [key for key in i18n.TEXTS["en"] if not re.search(rf"""["']{key}["']""", code)] == []


def test_polish_text_lives_only_in_the_dictionary():
    """Komentarze i opisy funkcji są po polsku, ale żaden napis w kodzie."""
    for path in SOURCES:
        if path.name == "i18n.py":
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        docs = {
            id(node.body[0].value)
            for node in ast.walk(tree)
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef)) and node.body
            and isinstance(node.body[0], ast.Expr)
        }
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs:
                assert not POLISH.search(node.value), f"{path.name}:{node.lineno}: {node.value}"


@pytest.mark.parametrize("choice", ["pl", "en"])
def test_csv_columns_do_not_depend_on_the_language(tmp_path, choice):
    i18n.choose(choice)
    path = tmp_path / "Liked_Songs.csv"
    path.write_text(
        "Track URI,Track Name,Album Name,Artist Name(s),Duration (ms),Added At\n"
        "spotify:track:a,Song,Album,One;Two,3600000,2026-01-01\n",
        encoding="utf-8-sig",
    )
    (track,) = load_library(path).tracks
    assert (track.uri, track.name, track.album, track.artists) == ("spotify:track:a", "Song", "Album", "One, Two")
    assert (track.duration_ms, track.added_at) == (3600000, "2026-01-01")


def test_settings_written_before_the_change_still_load(tmp_path):
    pytest.importorskip("dotenv")
    env = tmp_path / ".env"
    old = "SPOTIFY_CLIENT_ID=abc\nSPOTIFY_CLIENT_SECRET=def\nSPOTIFY_REDIRECT_URI=http://127.0.0.1:9999/callback\nCSV_FILE=Moje.csv\n"
    env.write_text(old, encoding="utf-8")
    config = service.load_config(env)
    assert (config.client_id, config.client_secret, config.csv_file, config.language) == ("abc", "def", "Moje.csv", "auto")
    config.language = "en"
    service.save_config(env, config, ["language"])
    assert env.read_text(encoding="utf-8") == old + "RELIKED_LANG=en\n"
    assert service.load_config(env).language == "en"


@pytest.mark.parametrize("env, expected", [("pl_PL.UTF-8", "pl"), ("de_DE.UTF-8", "en"), ("C", "en")])
def test_system_language(monkeypatch, env, expected):
    monkeypatch.setattr(i18n.sys, "platform", "linux")
    monkeypatch.setenv("LC_ALL", env)
    i18n.choose("auto")
    assert i18n.language() == expected
    i18n.choose("coś innego")
    assert i18n.language() == expected
    i18n.choose_from_args(["--demo", "--lang", "pl"], default="en")
    assert i18n.language() == "pl"


def test_error_on_the_screen_follows_the_language(tmp_path):
    with pytest.raises(CsvError) as error:
        load_library(tmp_path / "nope.csv")
    i18n.choose("pl")
    assert str(error.value) == "Nie znaleziono pliku: nope.csv"
    i18n.choose("en")
    assert str(error.value) == "File not found: nope.csv"


def test_english_numbers():
    i18n.choose("en")
    assert format_hours(5_400_000) == "1.5 h"
    assert [i18n.tr("n_songs", n) for n in (0, 1, 2, 22)] == ["0 songs", "1 song", "2 songs", "22 songs"]
