"""Tests for the empty coffee cup text entry."""

import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("entry_main", HERE / "main.py")
entry_main = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(entry_main)


def test_text_length():
    assert 120 <= len(entry_main.TEXT) <= 150
    assert len(entry_main.TEXT) <= 160


def test_text_content():
    text = entry_main.TEXT
    assert "3:00 PM" in text
    assert "mug" in text.lower()
    assert "refill" in text.lower()


def test_output_contract():
    source = (HERE / "main.py").read_text(encoding="utf-8")
    assert "/output/entry.txt" in source
    assert "try:" in source
    assert "except Exception" in source


if __name__ == "__main__":
    test_text_length()
    test_text_content()
    test_output_contract()
    print(f"OK ({len(entry_main.TEXT)} chars): {entry_main.TEXT}")
