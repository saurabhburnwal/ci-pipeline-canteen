"""Unit tests for the pure functions in app.py.

These tests do not start the HTTP server. They exercise
`parse_menu` and `current_menu` only.
"""

from app import parse_menu, current_menu


def test_parse_menu_valid_lines():
    lines = [
        "chai|🍵|Chai|10",
        "samosa|🥟|Samosa|15",
        "dosa|🥞|Dosa|40",
    ]
    assert parse_menu(lines) == [
        {"id": "chai", "emoji": "🍵", "name": "Chai", "price": 10},
        {"id": "samosa", "emoji": "🥟", "name": "Samosa", "price": 15},
        {"id": "dosa", "emoji": "🥞", "name": "Dosa", "price": 40},
    ]


def test_parse_menu_skips_invalid_lines():
    lines = [
        "chai|🍵|Chai|10",
        "badline",
        "samosa|🥟|Samosa|notaprice",
        "|🥟|Samosa|15",
        "dosa|🥞|Dosa|40|extra",
        "",
    ]
    assert parse_menu(lines) == [
        {"id": "chai", "emoji": "🍵", "name": "Chai", "price": 10},
        {"id": "dosa", "emoji": "🥞", "name": "Dosa", "price": 40},
    ]


def test_parse_menu_empty_input():
    assert parse_menu([]) == []
    assert parse_menu(["   "]) == []


def test_current_menu_falls_back_to_env(monkeypatch, tmp_path):
    nonexistent = tmp_path / "nope" / "menu.txt"
    monkeypatch.setattr("app.MENU_FILE", nonexistent)
    monkeypatch.setenv("MENU", "tea|☕|Tea|5")
    assert current_menu() == [{"id": "tea", "emoji": "☕", "name": "Tea", "price": 5}]


def test_current_menu_file_wins_over_env(monkeypatch, tmp_path):
    menu_file = tmp_path / "menu.txt"
    menu_file.write_text("coffee|☕|Coffee|8\n", encoding="utf-8")
    monkeypatch.setattr("app.MENU_FILE", menu_file)
    monkeypatch.setenv("MENU", "tea|☕|Tea|5")
    assert current_menu() == [{"id": "coffee", "emoji": "☕", "name": "Coffee", "price": 8}]
