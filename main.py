#!/usr/bin/env python3
"""Write the one-line late excuse to the grader output directory."""
import os

ENTRY = (
    "Sorry I'm late — the carousel operator wouldn't stop the ride "
    "until my horse won, and it finished last 7 times."
)


def validate_gate(text):
    """Gate: UTF-8 text of 1 to 200 characters, one line, not only space."""
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    text.encode("utf-8")
    return True


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate_shape(text):
    """Shape: an excuse for being late with a scene and a number."""
    assert text.startswith("Sorry I'm late"), "entry must excuse being late"
    assert any(ch.isdigit() for ch in text), "entry needs a concrete number"
    assert 82 <= len(text.encode("utf-8")) <= 153, "entry byte target"
    return True


def main():
    validate_gate(ENTRY)
    validate_shape(ENTRY)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
