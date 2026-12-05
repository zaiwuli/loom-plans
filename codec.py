#!/usr/bin/env python3
"""Loom zero-dependency codec for .loom.tree and .loom.plan files (LOOM1 format)."""

import base64
import json
import sys
import zlib
from pathlib import Path
from typing import Any

PREFIX = "LOOM1:"
SALT = b"LoomWeaveSalt#2026!NAS"


def _xor_bytes(data: bytes) -> bytes:
    n = len(SALT)
    return bytes(b ^ SALT[i % n] for i, b in enumerate(data))


def encode_payload(obj: Any) -> str:
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    compressed = zlib.compress(raw, level=9)
    obfuscated = _xor_bytes(compressed)
    return PREFIX + base64.b64encode(obfuscated).decode("ascii")


def decode_payload(text: str) -> Any:
    s = text.strip()
    if s.startswith(PREFIX):
        s = s[len(PREFIX):]
    obfuscated = base64.b64decode(s)
    compressed = _xor_bytes(obfuscated)
    raw = zlib.decompress(compressed)
    return json.loads(raw.decode("utf-8"))


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("encode", "decode"):
        print("Usage: python3 codec.py <encode|decode> <input_file> [output_file]")
        sys.exit(1)
    mode, src = sys.argv[1], Path(sys.argv[2])
    if mode == "decode":
        res = json.dumps(decode_payload(src.read_text("utf-8")), ensure_ascii=False, indent=2)
    else:
        res = encode_payload(json.loads(src.read_text("utf-8")))
    if len(sys.argv) >= 4:
        Path(sys.argv[3]).write_text(res, encoding="utf-8")
    else:
        print(res)
