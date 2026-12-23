#!/usr/bin/env python3
"""Further checks, written after the first look at the results of the main set: inputs_further_checks/.

forces_*: O2 with a stretched bond (1.30 Angstrom), forces and stress from the singlet start with RELAX_MULTIPLICITY against the triplet start.
no_added_mos_*: O2 without ADDED_MOS, the multiplicity cannot change and a message has to appear.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "inputs_further_checks")
os.makedirs(OUT, exist_ok=True)
runs = []


def add(new, old, changes):
    with open(os.path.join(HERE, "inputs", old + ".inp")) as f:
        text = f.read().replace(old, new)
    for a, b in changes:
        assert a in text, (new, a)
        text = text.replace(a, b)
    with open(os.path.join(OUT, new + ".inp"), "w") as f:
        f.write(text)
    runs.append(new)


stretch = [("RUN_TYPE ENERGY\n", "RUN_TYPE ENERGY_FORCE\n"), ("  &DFT\n", "  STRESS_TENSOR ANALYTICAL\n  &DFT\n"),
           ("0.1006666667", "0.1083333333"),
           ("  &SUBSYS\n", "  &PRINT\n    &FORCES\n    &END FORCES\n    &STRESS_TENSOR\n    &END STRESS_TENSOR\n  &END PRINT\n  &SUBSYS\n")]
for kp in ("nokp", "gamma", "gamma_real", "k222_full", "k222_symmetry"):
    add(f"forces_{kp}_singlet_start_relax", f"O2_m1_{kp}_relax", stretch)
for kp in ("nokp", "gamma", "k222_full", "k222_symmetry"):
    add(f"forces_{kp}_triplet_fixed", f"O2_m3_{kp}_fixed", stretch)
for kp in ("nokp", "gamma"):
    add(f"no_added_mos_{kp}", f"O2_m1_{kp}_relax", [("      ADDED_MOS 6 6\n", "")])
with open(os.path.join(HERE, "runs_further_checks.txt"), "w") as f:
    f.writelines(f"{name} 1\n" for name in runs)
