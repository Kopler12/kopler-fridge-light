# SPDX-License-Identifier: MIT
# A quiet witness to midnight cake rescues and very convenient dog alibis.
import os
from pathlib import Path

LINE = "I lit you at 3 a.m. finishing your sister's birthday cake — 'the icing was melting' — then you blamed the dog at breakfast and fed him a crumb for evidence."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
