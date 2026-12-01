#!/usr/bin/env python3
"""Publish the bundled one-line horoscope as the grader's output file."""

import os

OUTPUT_NAME = "entry.txt"
FALLBACK_DIR = "/output"


def _source_bytes():
    folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, OUTPUT_NAME)
    with open(path, "rb") as reader:
        payload = reader.read()
    if not payload or b"\x00" in payload:
        raise ValueError("entry payload is empty or contains NUL bytes")
    return payload


def _destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR
    return os.path.join(folder, OUTPUT_NAME)


def main():
    payload = _source_bytes()
    destination = _destination()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    descriptor = os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(descriptor, payload)
    finally:
        os.close(descriptor)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
