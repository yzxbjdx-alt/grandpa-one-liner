#!/usr/bin/env python3
"""Grandpa one-liner for make.fun.

Public verdict: the soup was fine. Private arrangement: the dog
and grandpa have a system now. The second beat quietly explains
where the soup actually went.
"""
import os

LINE = ("Tell your mother the soup was fine. Between us, "
        "the dog and I have an arrangement now.")


def entry_path():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def validate(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == LINE + "\n", "entry must hold the exact line"
    assert text.count("\n") == 1, "one line only"
    assert 0 < len(LINE) <= 280, "line length out of range"
    assert "soup was fine" in LINE and "arrangement" in LINE
    return True


def main():
    path = entry_path()
    write_entry(path)
    validate(path)
    print(LINE)


if __name__ == "__main__":
    main()
