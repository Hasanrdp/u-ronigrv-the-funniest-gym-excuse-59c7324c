"""Funniest gym excuse — one-line entry.

Writes the pinned one-liner to ``entry.txt`` inside the output directory
(``$OUTPUT_DIR`` when set, otherwise ``/output``). The line is emitted
byte-for-byte, with no trailing newline, and the program verifies its own
output against the pinned length and SHA-256 before exiting.
"""

import hashlib
import os
import sys

ENTRY = (
    "I did one squat this morning and my knees made a sound like someone "
    "opening a bag of crisps in a library, so I took it as a sign."
)

EXPECTED_BYTES = 129
EXPECTED_SHA256 = (
    "92850114fd36d91774e77d02d9db5fa548ff74cd9b2e7be64bd1fb7b966afd0f"
)


def main() -> int:
    """Write ENTRY to entry.txt and verify it byte-for-byte."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            f"error: expected {EXPECTED_BYTES} bytes, got {len(data)}",
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("error: sha256 mismatch", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
