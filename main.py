"""Pitch a Game in One Line — make.fun entry (program/v1).

Writes one pitch line (a string literal) to the entry file.
Default output path is /output/entry.txt (the grader provides it);
set the ENTRY_OUTPUT env var to redirect it (used for local testing).
Deterministic: every run writes the exact same bytes.
"""
import os

ENTRY = (
    "DEAD LETTER OFFICE: sort undelivered mail for the dead \u2014 open one "
    "letter and a stranger's whole day rewrites itself around your reply."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
