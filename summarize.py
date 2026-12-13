"""Summarize the submitted EGFR binder designs.

Reads data/designs.csv — the submission record exported from Proteinbase — and
prints a per-design table plus a per-class rollup of the in-silico metrics.

Usage:
    python summarize.py
"""

import csv
import json
import pathlib
import statistics

CSV_PATH = pathlib.Path(__file__).parent / "data" / "designs.csv"

# (method, metric) keys as they appear in the Proteinbase evaluation records
PLDDT = ("esmfold2", "esmfold_plddt")
MPNN = ("esmfold2", "proteinmpnn_score")
CLASS = ("proteintyper", "design_class")
FOLD = ("proteintyper", "classification")


def load(path=CSV_PATH):
    """Return one dict per design, with its evaluations flattened."""
    with open(path, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            evals = {
                (e.get("method"), e.get("metric")): e.get("value")
                for e in json.loads(row["evaluations"] or "[]")
            }
            yield {
                "id": next(iter(row.values())),      # Proteinbase short id
                "name": row["name"],
                "sequence": row["sequence"],
                "length": len(row["sequence"]),
                "design_class": evals[CLASS],
                "fold": evals[FOLD],
                "plddt": float(evals[PLDDT]),
                "mpnn": float(evals[MPNN]),
            }


def main():
    designs = sorted(load(), key=lambda d: (d["design_class"], -d["plddt"]))

    width = max(len(d["name"]) for d in designs)
    print(f"{'design'.ljust(width)}  {'id':<20} {'len':>4} {'class':<12} "
          f"{'pLDDT':>6} {'MPNN':>5}")
    print("-" * (width + 52))
    for d in designs:
        print(f"{d['name'].ljust(width)}  {d['id']:<20} {d['length']:>4} "
              f"{d['design_class']:<12} {d['plddt']:>6.1f} {d['mpnn']:>5.2f}")

    print(f"\n{len(designs)} designs\n")

    for cls in sorted({d["design_class"] for d in designs}):
        group = [d for d in designs if d["design_class"] == cls]
        plddt = [d["plddt"] for d in group]
        mpnn = [d["mpnn"] for d in group]
        print(f"{cls:<12} n={len(group):<3} "
              f"pLDDT {min(plddt):.1f}-{max(plddt):.1f} "
              f"(mean {statistics.mean(plddt):.1f})   "
              f"MPNN {min(mpnn):.2f}-{max(mpnn):.2f}")

    print("\nNote: these are monomer-level metrics. esmfold2_iptm is 0 for every design,")
    print("so none of them describe the predicted binder-target interface.")


if __name__ == "__main__":
    main()
