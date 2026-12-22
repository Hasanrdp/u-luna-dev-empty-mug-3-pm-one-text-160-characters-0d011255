"""Empty Mug, 3 PM: one text, at most 160 characters."""

import hashlib
import os
from pathlib import Path

TEXT = (
    "3 PM. Empty since lunch, so I've started naming the dust motes. "
    "Gary says refill me. Gary has never once been wrong."
)


EXPECTED_BYTES = 116
EXPECTED_SHA256 = "92367994c69a68166dd272136ee9101e16475d14f3d716ba173833c67021553c"


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    data = TEXT.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
