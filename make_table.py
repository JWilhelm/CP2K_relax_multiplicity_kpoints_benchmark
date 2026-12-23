#!/usr/bin/env python3
"""Compare every run with its reference and write table_all_cases.md and counts.txt.

Part 1: RELAX_MULTIPLICITY with k-points, no smearing. Reference: the run of the same cell without k-points (Gamma point)
        or of the 2x2x2 supercell without k-points (2x2x2 mesh), same start multiplicity, RELAX_MULTIPLICITY set as well.
Part 2: runs that have to stay identical in all digits (no RELAX_MULTIPLICITY, or no k-points, or smearing).
"""
import os

from make_inputs import SYSTEMS
from parse_output import read

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER, FIX = "outputs_current_master", "outputs_pull_request"
MOMENT_TOLERANCE = 0.01  # unpaired electrons per cell
ENERGY_TOLERANCE = {1: 2.0e-4, 8: 1.0e-3}  # Hartree per cell; larger for the supercell, whose real-space grid differs
KP_GAMMA = ("gamma", "gamma_real")
KP_MESH = ("k222_full", "k222_inversion", "k222_symmetry", "k222_real")


def get(folder, name):
    return read(os.path.join(HERE, folder, name + ".out"))


def show(r, ncell=1):
    if r["energy"] is None:
        return "no result"
    text = f"{r['energy']/ncell:.5f}, {r['moment']/ncell:.3f}"
    if not r["converged"]:
        text += " (not converged)"
    electrons = round(r["electrons"])
    if abs(r["electrons"] - electrons) > 1.0e-3:
        text += f" ({r['electrons']:.3f} electrons)"
    return text


def verdict(r, ref, ncell):
    if not ref["converged"]:
        return "reference not converged"
    if not r["converged"]:
        return "not converged"
    ok = (abs(r["moment"] - ref["moment"]/ncell) < MOMENT_TOLERANCE
          and abs(r["energy"] - ref["energy"]/ncell) < ENERGY_TOLERANCE[ncell])
    if ok:
        return "right"
    # another self-consistent solution (e.g. of Fe) that lies below the one of the reference run
    lower = r["energy"] < ref["energy"]/ncell - ENERGY_TOLERANCE[ncell]
    return "other solution with lower energy" if lower else "wrong"


def main():
    out = ["# Table of all test cases", "",
           "Energies in Hartree per cell, magnetic moments (number of unpaired electrons) per cell.", "",
           "## RELAX_MULTIPLICITY with k-points, without smearing", "",
           "| run | reference without k-points: energy, moment | the current CP2K master | | this pull request | |",
           "|---|---|---|---|---|---|"]
    count = {MASTER: {}, FIX: {}}
    for system, (_, _, starts, _) in SYSTEMS.items():
        for mult in starts:
            for kp in KP_GAMMA + KP_MESH:
                names = [f"{system}_m{mult}_{kp}_relax"]
                if mult == starts[0] and kp == "k222_symmetry":
                    names += [names[0] + f"_2ranks_groupsize{n}" for n in (2, 1)]
                ncell = 1 if kp in KP_GAMMA else 8
                ref = get(MASTER, f"{system}_m{mult}_{'nokp' if ncell == 1 else 'supercell'}_relax")
                for name in names:
                    row = [name, show(ref, ncell)]
                    for folder in (MASTER, FIX):
                        r = get(folder, name)
                        v = verdict(r, ref, ncell)
                        count[folder].setdefault(system, {}).setdefault(v, []).append(name)
                        row += [show(r), v]
                    out.append("| " + " | ".join(row) + " |")
    out += ["", "## Runs that have to stay identical", "",
            "| run | the current CP2K master: energy, moment | this pull request | |", "|---|---|---|---|"]
    same, different = 0, []
    with open(os.path.join(HERE, "runs.txt")) as f:
        names = [line.split()[0] for line in f]
    for name in names:
        if "supercell" in name or (("_gamma" in name or "_k222" in name) and "smear" not in name and "relax" in name):
            continue
        a, b = get(MASTER, name), get(FIX, name)
        identical = a["energy"] is not None and a == b
        same += identical
        if not identical:
            different.append(name)
        out.append(f"| {name} | {show(a)} | {show(b)} | {'identical' if identical else 'DIFFERENT'} |")
    with open(os.path.join(HERE, "table_all_cases.md"), "w") as f:
        f.write("\n".join(out) + "\n")
    lines = []
    for folder in (MASTER, FIX):
        total = {}
        for system, verdicts in count[folder].items():
            lines.append(f"{folder} {system}: " + ", ".join(f"{len(v)} {k}" for k, v in sorted(verdicts.items())))
            for k, v in verdicts.items():
                total[k] = total.get(k, 0) + len(v)
        lines.append(f"{folder} TOTAL {sum(total.values())}: {total}")
    lines.append(f"identical {same} of {same + len(different)}; different: {different}")
    with open(os.path.join(HERE, "counts.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
