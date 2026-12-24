"""Testy wczytywania eksportu z Exportify i pomocniczych funkcji (bez sieci i bez GUI)."""

import pytest

from reliked import i18n
from reliked.i18n import plural, tr
from reliked.library import (
    CsvError,
    Track,
    format_duration,
    format_hours,
    import_order,
    load_library,
)

HEADER = "Track URI,Track Name,Artist Name(s),Album Name,Track Duration (ms),Added At\n"


@pytest.fixture(autouse=True)
def polish():
    i18n.choose("pl")
    yield
    i18n.choose("auto")


def write_csv(tmp_path, body, name="liked.csv", header=HEADER):
    path = tmp_path / name
    path.write_text(header + body, encoding="utf-8-sig")
    return path


# ── load_library ────────────────────────────────────────────────────────────
def test_loads_tracks_and_counts_artists(tmp_path):
    path = write_csv(
        tmp_path,
        "spotify:track:a,Song A,Artist One;Artist Two,Album X,180000,2024-01-01T10:00:00Z\n"
        "spotify:track:b,Song B,Artist One,Album Y,200500,2024-02-01T10:00:00Z\n",
    )
    lib = load_library(path)
    assert [t.uri for t in lib.tracks] == ["spotify:track:a", "spotify:track:b"]
    assert lib.tracks[0].artists == "Artist One, Artist Two"
    assert lib.artist_count == 2
    assert lib.total_ms == 380500
    assert lib.duplicates == 0


def test_duplicates_are_skipped_and_counted(tmp_path):
    path = write_csv(
        tmp_path,
        "spotify:track:a,A,X,Al,1000,2024-01-01\nspotify:track:a,A again,X,Al,1000,2024-01-02\n",
    )
    lib = load_library(path)
    assert len(lib.tracks) == 1
    assert lib.duplicates == 1


def test_rows_without_uri_are_ignored(tmp_path):
    lib = load_library(write_csv(tmp_path, ",No uri,X,Al,1000,\nspotify:track:a,A,X,Al,1000,\n"))
    assert len(lib.tracks) == 1


def test_missing_fields_get_defaults(tmp_path):
    lib = load_library(write_csv(tmp_path, "spotify:track:a,,,,notanumber,\n"))
    track = lib.tracks[0]
    assert track.name == track.artists == ""  # lista pokazuje wtedy „Bez tytułu” i „Nieznany wykonawca”
    assert track.duration_ms == 0


def test_local_files_are_not_importable(tmp_path):
    lib = load_library(write_csv(tmp_path, "spotify:local:x,Local,X,Al,1000,\nspotify:track:a,A,X,Al,1000,\n"))
    assert [t.uri for t in lib.importable] == ["spotify:track:a"]


def test_accepts_spotify_uri_column_name(tmp_path):
    path = write_csv(tmp_path, "spotify:track:a,A\n", header="Spotify URI,Track Name\n")
    assert load_library(path).uri_column == "Spotify URI"


@pytest.mark.parametrize(
    "name, header, body, message",
    [
        ("notes.txt", HEADER, "spotify:track:a,A,X,Al,1,\n", "CSV"),
        ("liked.csv", "Foo,Bar\n", "1,2\n", "kolumny z URI"),
        ("liked.csv", HEADER, "", "żadnych utworów"),
    ],
)
def test_invalid_files_raise_csv_error(tmp_path, name, header, body, message):
    path = write_csv(tmp_path, body, name=name, header=header)
    with pytest.raises(CsvError, match=message):
        load_library(path)


def test_missing_file_raises_csv_error(tmp_path):
    with pytest.raises(CsvError, match="Nie znaleziono pliku"):
        load_library(tmp_path / "nope.csv")


# ── import_order ────────────────────────────────────────────────────────────
def make_track(uri, added):
    return Track(uri=uri, name=uri, artists="X", album="Al", duration_ms=1000, added_at=added)


def test_import_order_is_oldest_first_when_dates_known():
    tracks = [make_track("c", "2024-03"), make_track("a", "2024-01"), make_track("b", "2024-02")]
    assert [t.uri for t in import_order(tracks)] == ["a", "b", "c"]


def test_import_order_reverses_file_order_without_dates():
    tracks = [make_track("a", ""), make_track("b", "2024-01")]
    assert [t.uri for t in import_order(tracks)] == ["b", "a"]


# ── formatowanie ────────────────────────────────────────────────────────────
@pytest.mark.parametrize("ms, expected", [(0, "0:00"), (59_400, "0:59"), (61_000, "1:01"), (3_599_000, "59:59")])
def test_format_duration(ms, expected):
    assert format_duration(ms) == expected


def test_format_hours_uses_decimal_comma():
    assert format_hours(5_400_000) == "1,5 h"


@pytest.mark.parametrize(
    "n, word",
    [(1, "utwór"), (2, "utwory"), (4, "utwory"), (5, "utworów"), (12, "utworów"), (22, "utwory"), (112, "utworów"), (0, "utworów")],
)
def test_polish_plural(n, word):
    assert plural(n, "utwór", "utwory", "utworów") == word


def test_count_joins_number_and_word():
    assert tr("n_songs", 3) == "3 utwory"


def test_track_cover_index_is_stable_per_album():
    a = Track("u1", "S1", "X", "Same Album", 1, "")
    b = Track("u2", "S2", "Y", "Same Album", 1, "")
    assert a.cover_index == b.cover_index
    assert a.duration == "0:00"
