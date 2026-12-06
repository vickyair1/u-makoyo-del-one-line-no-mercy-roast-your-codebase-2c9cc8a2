"""One Line, No Mercy: Roast Your Codebase (make.fun program/v1 entry).

Writes the single roast line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, else /output). Deterministic: the same
bytes on every run, standard library only, no network, no clock.
The roast names one specific schema flaw — a unique index on
(email, created_at) — and lands its pitch-deck consequence.
"""

import os

LINE = (
    "Our unique index is on (email, created_at), so one user registered "
    "300 times; the pitch deck counts registrations as users: 300,000 of them."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
