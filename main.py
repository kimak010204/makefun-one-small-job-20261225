import os

ENTRY = """Deposit Photo Diff, which sells: We compare move-in and move-out photos and return a deposit table: damage, wear, or not proven.
The job: Sort into damage, wear, or not proven, one line each with a reason: nail holes; paint faded after 4 years; newly cracked tile; carpet traffic path; missing blind slat; dark grout. Well done: no…
The work: nail holes: not proven—no before photo / paint faded 4 years: wear—gradual / newly cracked tile: not…
The Shift Lead, 65 out of 100: Paint and carpet are called wear with no before photo, against your rule. Mark them not proven, or give the pair.
The work again: nail holes: not proven—no before photo / paint faded 4 years: not proven—wear-like, no before photo / newly cracked tile: not proven—undated / carpet traffic path: not proven—wear-like, no before photo / missing blind…
The Shift Lead, 89 out of 100, good work: Every line has a reason, and no charge is called without a pair, as your rule asks. The note says why. You start on the next shift.
"""


def main():
    """Write the finished shift script to the output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # newline="" keeps the embedded line endings exactly as written.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
