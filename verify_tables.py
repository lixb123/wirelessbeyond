"""Verify source hashes, selected contrasts and figure inputs without external dependencies."""
import csv
from hashlib import sha256
from math import isclose
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def rows(filename):
    with (ROOT / "tables" / filename).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main_room(filename):
    return [row for row in rows(filename)
            if row["room"] == "1" and row["scenario"] == "main"]


def check():
    if not __debug__:
        raise RuntimeError("Run with normal Python settings so assertions are enabled.")
    checksums = (ROOT / "SHA256SUMS").read_text(encoding="utf8").splitlines()
    for entry in checksums:
        digest, name = entry.split("  ", 1)
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name

    tables = {}
    for prefix, pair in [("", ("Value", "Simple")), ("cap_", ("Save", "BestGap"))]:
        summaries = {r["policy"]: r for r in main_room(prefix + "summary.csv")}
        tables[prefix] = summaries
        people = main_room(prefix + "people.csv")
        for policy in pair:
            subset = [r for r in people if r["policy"] == policy]
            assert len(subset) == len({r["user"] for r in subset}) == 9
            for metric in ("acc", "busy"):
                value = mean(float(row[metric]) for row in subset)
                assert isclose(value, float(summaries[policy][metric]), abs_tol=1e-10)
        a, b = pair
        delta = float(summaries[a]["acc"]) - float(summaries[b]["acc"])
        cost = 100 * (float(summaries[a]["busy"]) / float(summaries[b]["busy"]) - 1)
        target = (0.496, -0.54) if prefix else (0.811, 5.94)
        assert (round(delta, 3), round(cost, 2)) == target
        print(f"{a} minus {b}  {delta:+.3f} percentage points, {cost:+.2f}% cost")

    first = tables[""]
    assert first["Wait3"]["busy"] == first["Deadline"]["busy"]
    for policy, expected in [("Wait3", 20.746), ("Deadline", 50.114),
                             ("Cut", 45.972), ("Mid", 58.509), ("Prefix", 58.457)]:
        assert round(float(first[policy]["acc"]), 3) == expected
    print(f"Verified {len(checksums)} file hashes and the selected Room 1 comparisons.")


if __name__ == "__main__":
    check()
