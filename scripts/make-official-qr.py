#!/usr/bin/env python3
"""Generate official-guide QR PNGs for portal builds (no external APIs)."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

GUIDE = "https://gamebar777.github.io/guides/seishun-chronicle/"
ROOT = Path(__file__).resolve().parent
VENV = Path("/tmp/qrenv")


def generate(source: str, out_dir: Path) -> None:
    import segno

    out_dir.mkdir(parents=True, exist_ok=True)
    for kind in ("title", "ending"):
        url = f"{GUIDE}?utm_source={source}&utm_medium={kind}"
        qr = segno.make(url, error="m")
        dest = out_dir / f"official-qr-{kind}.png"
        qr.save(dest, scale=6, border=2, dark="#6a2048", light="#ffffff")
        print(f"wrote {dest} ({dest.stat().st_size} bytes) {url}")


def ensure_segno() -> None:
    try:
        import segno  # noqa: F401
        return
    except ImportError:
        pass
    py = VENV / "bin" / "python"
    pip = VENV / "bin" / "pip"
    if not py.exists():
        subprocess.check_call([sys.executable, "-m", "venv", str(VENV)])
    subprocess.check_call([str(pip), "install", "-q", "segno"])
    subprocess.check_call([str(py), str(Path(__file__).resolve()), *sys.argv[1:]])
    raise SystemExit(0)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="plicy", choices=("plicy", "itch"))
    parser.add_argument("--out", default=str(ROOT / "qr"))
    args = parser.parse_args()
    ensure_segno()
    generate(args.source, Path(args.out))


if __name__ == "__main__":
    main()
