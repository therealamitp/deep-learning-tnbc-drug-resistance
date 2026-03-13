#!/opt/homebrew/bin/python3

from __future__ import annotations

import csv
import re
from pathlib import Path


RUNINFO_TSV = Path("/Users/ircmaclab/Desktop/amit/srp114962_runinfo.tsv")
PROJECT_DIR = Path("/Users/ircmaclab/Desktop/amit/srp114962_resistance_sse_phyddle")
DATA_DIR = PROJECT_DIR / "data"
SELECTED_CELLS_TSV = DATA_DIR / "ktn102_first_pass_cells.tsv"
SUPPORT_TSV = DATA_DIR / "ktn102_bulk_support.tsv"
MANIFEST_TSV = DATA_DIR / "ktn102_first_pass_manifest.tsv"


def cell_index(alias: str) -> int:
    match = re.search(r"cells(\d+)$", alias)
    if match is None:
        raise ValueError(f"Could not extract cell index from {alias}")
    return int(match.group(1))


def main() -> int:
    rows = list(csv.DictReader(RUNINFO_TSV.open(), delimiter="\t"))

    bulk_rows = [
        row
        for row in rows
        if row["sample_alias"] in {"KTN1020", "KTN102OP", "KTN102Blood"}
    ]
    pre_rows = [
        row
        for row in rows
        if row["sample_alias"].startswith("KTN1020cells")
        and row["library_strategy"] == "RNA-Seq"
    ]
    post_rows = [
        row
        for row in rows
        if row["sample_alias"].startswith("KTN102OPcells")
        and row["library_strategy"] == "RNA-Seq"
    ]

    pre_rows = sorted(pre_rows, key=lambda row: cell_index(row["sample_alias"]))[:64]
    post_rows = sorted(post_rows, key=lambda row: cell_index(row["sample_alias"]))[:64]

    selected_fields = [
        "run_accession",
        "sample_accession",
        "sample_alias",
        "library_strategy",
        "proposed_binary_state",
        "use_for_tree_and_trait_matrix",
        "notes",
    ]
    with SELECTED_CELLS_TSV.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=selected_fields, delimiter="\t")
        writer.writeheader()
        for row in pre_rows:
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": row["sample_alias"],
                    "library_strategy": row["library_strategy"],
                    "proposed_binary_state": "0_non_resistant",
                    "use_for_tree_and_trait_matrix": "yes",
                    "notes": "first-pass KTN102 pre-chemotherapy single cell",
                }
            )
        for row in post_rows:
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": row["sample_alias"],
                    "library_strategy": row["library_strategy"],
                    "proposed_binary_state": "1_resistant",
                    "use_for_tree_and_trait_matrix": "yes",
                    "notes": "first-pass KTN102 post-chemotherapy single cell",
                }
            )

    support_fields = [
        "run_accession",
        "sample_accession",
        "sample_alias",
        "library_strategy",
        "role",
        "notes",
    ]
    with SUPPORT_TSV.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=support_fields, delimiter="\t")
        writer.writeheader()
        for row in sorted(bulk_rows, key=lambda row: row["sample_alias"]):
            alias = row["sample_alias"]
            role = "matched_normal_support"
            notes = "use for germline filtering / rooting support"
            if alias == "KTN1020":
                role = "bulk_pre_treatment_support"
                notes = "use for patient-specific variant panel and pre-treatment reference"
            elif alias == "KTN102OP":
                role = "bulk_post_treatment_support"
                notes = "use for patient-specific variant panel and resistant-state reference"
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": alias,
                    "library_strategy": row["library_strategy"],
                    "role": role,
                    "notes": notes,
                }
            )

    manifest_fields = [
        "run_accession",
        "sample_accession",
        "sample_alias",
        "library_strategy",
        "bucket",
        "proposed_binary_state",
        "use_for_tree_and_trait_matrix",
        "notes",
    ]
    with MANIFEST_TSV.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=manifest_fields, delimiter="\t")
        writer.writeheader()
        for row in pre_rows:
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": row["sample_alias"],
                    "library_strategy": row["library_strategy"],
                    "bucket": "selected_single_cell",
                    "proposed_binary_state": "0_non_resistant",
                    "use_for_tree_and_trait_matrix": "yes",
                    "notes": "selected first-pass pre-chemotherapy cell",
                }
            )
        for row in post_rows:
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": row["sample_alias"],
                    "library_strategy": row["library_strategy"],
                    "bucket": "selected_single_cell",
                    "proposed_binary_state": "1_resistant",
                    "use_for_tree_and_trait_matrix": "yes",
                    "notes": "selected first-pass post-chemotherapy cell",
                }
            )
        for row in sorted(bulk_rows, key=lambda row: row["sample_alias"]):
            alias = row["sample_alias"]
            writer.writerow(
                {
                    "run_accession": row["run_accession"],
                    "sample_accession": row["sample_accession"],
                    "sample_alias": alias,
                    "library_strategy": row["library_strategy"],
                    "bucket": "bulk_support",
                    "proposed_binary_state": "",
                    "use_for_tree_and_trait_matrix": "no",
                    "notes": "support-only run for variant calling and lineage anchoring",
                }
            )

    print(f"Wrote {SELECTED_CELLS_TSV}")
    print(f"Wrote {SUPPORT_TSV}")
    print(f"Wrote {MANIFEST_TSV}")
    print(f"Selected {len(pre_rows)} pre-treatment and {len(post_rows)} post-treatment single-cell runs")
    print(f"Selected {len(bulk_rows)} bulk support runs")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
