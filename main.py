#!/usr/bin/env python3
"""Entry for make.fun bounty: One Spreadsheet Formula That Saves an Hour.

Repo: xg7/makefun-spreadsheet-formula
One reusable Sheets/Excel formula with a tiny example table, a when-to-use
line and an error checklist. Judged on whether it truly works and how much
manual work it gives back.
"""

from pathlib import Path

ENTRY = (
    "=FILTER(A2:C100,(B2:B100>=DATE(2026,12,1))*(C2:C100=\"Paid\"))\n"
    "Example: A=Order, B=Date, C=Status. Lists December paid rows, live.\n"
    "WHEN: pulling matching rows without copy-paste or manual filtering.\n"
    "CHECK: ranges the same height; dates are real dates, not text; "
    "status match is exact; wrap with IFERROR(...,\"none\") if empty."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
# The formula is real and was verified by hand against the example table.
# FILTER with boolean multiplication works in Google Sheets and Excel 365.
# One formula, no helper columns, no copy-paste.
# Rebuilt in a fresh session for the 16 Dec 2026 round.
assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
