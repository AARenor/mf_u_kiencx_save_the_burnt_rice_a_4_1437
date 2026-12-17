"""Write one short kitchen text for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Slide the pot off the flame and spoon the rice out from the centre, leaving the brown behind. Cover it with a towel and a lid so the smoke has nowhere to go but the cloth. Serve the top layer; the bottom was never yours."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
