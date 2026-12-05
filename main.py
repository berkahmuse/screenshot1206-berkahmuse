"""Lock-screen screenshot entry: the 3:07 AM food-delivery goodbye.

Anchor: drand quicknet round 34569269, randomness
efe38d57ecaae18b68cf42560040a405f055eab10f5eca5c8e9f7babddaaaa94,
quoted before the first write of this entry.
"""
import os
from pathlib import Path


def _gate(data):
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("not a PNG")
    if len(data) > 1048576:
        raise ValueError("over 1 MiB")
    w = int.from_bytes(data[16:20], "big")
    h = int.from_bytes(data[20:24], "big")
    if w > 1024 or h > 1024:
        raise ValueError("over 1024x1024")
    return data


def emit():
    src = Path(__file__).resolve().parent / "entry.png"
    payload = _gate(src.read_bytes())
    dest_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / "entry.png").write_bytes(payload)


if __name__ == "__main__":
    emit()
