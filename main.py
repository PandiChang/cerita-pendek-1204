#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — entry writer.

Running this program writes the embedded Indonesian short story to
/output/entry.txt (falling back to ./output/entry.txt) and verifies
the written file byte-for-byte against the embedded story.
"""

import sys
from pathlib import Path

STORY = """Sela dan Ember Biru

Setiap subuh, Sela, sepuluh tahun, mengantre di sumur batu dengan ember biru retak. Ia selalu terakhir; orang dewasa menyelip di depan tubuh kecilnya. Di rumah ibunya demam dan bibit cabai di kaleng susu menunggu disiram, jadi ia tidak pulang sebelum embernya penuh.

Pagi itu tali timba putus. Ember jatuh ke dasar sumur yang gelap, air tinggal selutut. Orang-orang pergi. Sela mengikat gantungan jemuran bengkok pada tali rafia, tengkurap di bibir sumur yang dingin, dan mengulurkannya, memanggil embernya seperti memanggil kucing.

Kait tersangkut. Ia menarik perlahan sampai ember muncul, penuh lumpur dan seekor katak. Dari celah dinding tempat ember tersangkut, air jernih menyembur dan naik makin tinggi. Ember itu ternyata menyumbat mata air berminggu-minggu.

Sela berlari pulang, memberi air ke ibunya, lalu menyiram bibit cabai. Seminggu kemudian orang-orang membiarkannya mengisi ember lebih dulu, dan dua daun hijau muncul dari kaleng susu."""


def validate(story: str) -> None:
    if not story.strip():
        raise ValueError("story is empty or all whitespace")
    if not 1 <= len(story) <= 1000:
        raise ValueError(f"story length {len(story)} out of range 1-1000")


def target_path() -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> int:
    try:
        validate(STORY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    data = STORY.encode("utf-8")
    path = target_path()
    try:
        path.write_bytes(data)
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_bytes(data)
        path = fallback

    written = path.read_bytes()
    if written != data:
        print("error: read-back byte mismatch", file=sys.stderr)
        return 1
    try:
        decoded = written.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        print(f"error: read-back is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if decoded != STORY:
        print("error: read-back character mismatch", file=sys.stderr)
        return 1
    try:
        # Re-check the gate on the decoded text exactly as a checker
        # would: character count (not bytes) must be 1-1000 inclusive
        # and the text must not be all whitespace.
        validate(decoded)
    except ValueError as exc:
        print(f"error: read-back failed validation: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {path} ({len(STORY)} characters, {len(data)} bytes, UTF-8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
