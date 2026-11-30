#!/usr/bin/env python3
"""make.fun bounty entry: "Sum up 29 November's world news in one image".

The artwork lives in ``assets/entry.png`` next to this script: a single
square (1024x1024) editorial news-collage poster in flat vector style,
laid out like a newspaper front page under the banner
"THE WORLD IN A DAY — 29 NOV 2026". Its six panels sum up the day:

1. SPAIN SWINGS RIGHT   — Spain's parliament, a ballot box and Spanish
                          flags: the Spanish right's election surge.
2. HOUTHIS STRIKE SAUDI — a Middle East oil port under missile trails
                          and smoke: the Houthi strike on Saudi Arabia.
3. KYIV OFFERS A FREEZE — a snowy Ukrainian trench line, a map and a
                          white flag: Kyiv's offer to freeze the war.
4. ALASKA 7.4 QUAKE     — an icy Alaska coast crossed by a seismograph
                          waveform: the magnitude 7.4 earthquake.
5. SHENZHOU CREWS SWAP  — two astronaut crews exchanging a key at the
                          Chinese space station: the Shenzhou crew swap.
6. ANTONELLI WINS QATAR — a Formula 1 car under floodlights at night:
                          Antonelli's win at the Qatar Grand Prix.

Running this program copies that image, byte for byte, to
``/output/entry.png``. It uses only the Python standard library, needs
no network, and is deterministic: every run produces identical bytes.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "assets" / "entry.png"
DESTINATION = Path("/output/entry.png")


def copy_entry() -> None:
    """Copy the artwork stored next to this script to the output path."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


def verify_copy() -> int:
    """Return the output size, failing loudly if it differs from the source."""
    source_size = SOURCE.stat().st_size
    output_size = DESTINATION.stat().st_size
    if output_size != source_size:
        raise SystemExit(
            f"Copy verification failed: {DESTINATION} is {output_size} bytes, "
            f"expected {source_size} bytes from {SOURCE}"
        )
    return output_size


def main() -> None:
    copy_entry()
    size = verify_copy()
    print(f"Wrote {DESTINATION} ({size} bytes, verified against source)")


if __name__ == "__main__":
    main()
