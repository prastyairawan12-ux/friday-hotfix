#!/usr/bin/env python3
"""Friday 5 PM hotfix entry: write the chosen one-line commit message to
/output/entry.txt (UTF-8, mode 0644, verified after write)."""

import os
import stat

LINE = "Friday 5 PM hotfix: one line changed, three bugs fixed, four new ones born — ship it."
OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    # Write directly to the destination (no tempfile-then-rename), UTF-8.
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT, 0o644)

    # Verify after write: exact bytes, UTF-8, and mode 0644.
    with open(OUTPUT, "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "entry.txt content mismatch"
    assert len(LINE) == 85, "line length changed"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be a single non-blank line"
    mode = stat.S_IMODE(os.stat(OUTPUT).st_mode)
    assert mode == 0o644, f"entry.txt mode is {oct(mode)}, expected 0o644"
    print(f"Wrote {OUTPUT} ({len(raw)} bytes, mode 0644)")


if __name__ == "__main__":
    main()
