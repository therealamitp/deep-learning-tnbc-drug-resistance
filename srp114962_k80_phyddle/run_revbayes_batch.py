#!/opt/homebrew/bin/python3

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


PROJECT_DIR = Path("/Users/ircmaclab/Desktop/amit/srp114962_k80_phyddle")
REVBAYES_BIN = Path("/Users/ircmaclab/Desktop/amit/tools/revbayes-v1.3.2/bin/rb")
REV_SCRIPT = PROJECT_DIR / "sim_mol.Rev"
DUMMY_TAXON = "__phyddle_dummy__"


def add_dummy_taxon(dat_fn: Path) -> None:
    text = dat_fn.read_text()
    if DUMMY_TAXON in text:
        return

    lines = text.splitlines()
    matrix_idx = next(i for i, line in enumerate(lines) if line.strip().upper() == "MATRIX")

    ntax_idx = next(i for i, line in enumerate(lines) if "NTAX=" in line.upper())
    ntax_match = re.search(r"(?i)NTAX=(\d+)", lines[ntax_idx])
    if ntax_match is None:
        raise ValueError(f"Could not parse NTAX in {dat_fn}")
    ntax = int(ntax_match.group(1))
    lines[ntax_idx] = re.sub(r"(?i)NTAX=\d+", f"ntax={ntax + 1}", lines[ntax_idx], count=1)

    nchar_match = re.search(r"(?i)NCHAR=(\d+)", lines[ntax_idx])
    if nchar_match is None:
        raise ValueError(f"Could not parse NCHAR in {dat_fn}")
    nchar = int(nchar_match.group(1))
    lines.insert(matrix_idx + 1, f"{DUMMY_TAXON}   {'0' * nchar}")

    dat_fn.write_text("\n".join(lines) + "\n")


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        raise SystemExit("usage: run_revbayes_batch.py <out_path> <prefix> <start_idx> <batch_size>")

    out_path, prefix, start_idx, batch_size = argv[1:]
    subprocess.run(
        [str(REVBAYES_BIN), str(REV_SCRIPT), out_path, prefix, start_idx, batch_size],
        check=True,
        cwd=PROJECT_DIR,
    )

    start = int(start_idx)
    batch = int(batch_size)
    for idx in range(start, start + batch):
        add_dummy_taxon(Path(out_path) / f"{prefix}.{idx}.dat.nex")

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
