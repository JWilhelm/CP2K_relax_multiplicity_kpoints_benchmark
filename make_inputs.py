#!/usr/bin/env python3
"""Write all CP2K inputs of the benchmark "RELAX_MULTIPLICITY with k-points" to inputs/ and the list of runs to runs.txt.

The set was fixed before the first run. Nothing is removed from it later.
Columns of runs.txt: name, MPI ranks.
"""
import itertools
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "inputs")

# name: (cell vectors in Angstrom, atoms in fractional coordinates, start multiplicities (low, close, high), ADDED_MOS)
FCC = lambda a: [(0, a/2, a/2), (a/2, 0, a/2), (a/2, a/2, 0)]
CUB = lambda a, b, c: [(a, 0, 0), (0, b, 0), (0, 0, c)]
z_o2 = 0.604/6.0
SYSTEMS = {
    # molecules in a periodic box; O2 is a triplet with an exactly degenerate pi* pair
    "O2": (CUB(5.0, 5.0, 6.0), [("O", 0, 0, z_o2), ("O", 0, 0, -z_o2)], (1, 3, 5), 6),
    "CH3": (CUB(5.0, 5.5, 6.0), [("C", 0, 0, 0), ("H", 1.079/5.0, 0, 0), ("H", -0.5395/5.0, 0.93444/5.5, 0),
                                ("H", -0.5395/5.0, -0.93444/5.5, 0)], (2, 4), 6),
    "H2O": (CUB(5.0, 5.5, 6.0), [("O", 0, 0, 0), ("H", 0.757/5.0, 0, 0.587/6.0), ("H", -0.757/5.0, 0, 0.587/6.0)],
            (1, 3), 6),
    # ferromagnetic metals
    "Fe": (CUB(2.87, 2.87, 2.87), [("Fe", 0, 0, 0), ("Fe", 0.5, 0.5, 0.5)], (1, 5, 9), 12),
    "Ni": (CUB(3.52, 3.52, 3.52), [("Ni", 0, 0, 0), ("Ni", 0, 0.5, 0.5), ("Ni", 0.5, 0, 0.5), ("Ni", 0.5, 0.5, 0)],
           (1, 3, 9), 20),
    # magnetic insulator, ferromagnetic order, 5 unpaired electrons
    "MnO": (FCC(4.43), [("Mn", 0, 0, 0), ("O", 0.5, 0.5, 0.5)], (2, 6, 8), 10),
    # without magnetic moment: insulator and metal
    "Si": (FCC(5.43), [("Si", 0, 0, 0), ("Si", 0.25, 0.25, 0.25)], (1, 3), 8),
    "Al": (CUB(4.05, 4.05, 4.05), [("Al", 0, 0, 0), ("Al", 0, 0.5, 0.5), ("Al", 0.5, 0, 0.5), ("Al", 0.5, 0.5, 0)],
           (1, 3), 12),
}
VALENCE = {"O": 6, "C": 4, "H": 1, "Fe": 16, "Ni": 18, "Mn": 15, "Si": 4, "Al": 3}
RELAX_TOLERANCE = 1.0e-3  # Hartree

GRID = "      SCHEME MONKHORST-PACK 2 2 2\n      GAMMA_CENTERED T\n"
KPOINTS = {
    "nokp": None,
    "gamma": "      SCHEME GAMMA\n",
    "gamma_real": "      SCHEME GAMMA\n      WAVEFUNCTIONS REAL\n",
    "k222_full": GRID + "      FULL_GRID T\n",
    "k222_inversion": GRID,
    "k222_symmetry": GRID + "      SYMMETRY T\n",
    "k222_real": GRID + "      WAVEFUNCTIONS REAL\n",
    "supercell": None,
}


def write(name, system, mult, kpoints, relax, smear, fixed_moment=None, extra_kp=""):
    vectors, atoms, _, added = SYSTEMS[system]
    n = 2 if kpoints == "supercell" else 1
    ncell = n**3
    cell_mult = (mult - 1)*ncell + 1
    lines = ["&GLOBAL", f"  PROJECT {name}", "  RUN_TYPE ENERGY", "  PRINT_LEVEL MEDIUM", "&END GLOBAL",
             "&FORCE_EVAL", "  METHOD QUICKSTEP", "  &DFT",
             "    BASIS_SET_FILE_NAME BASIS_MOLOPT", "    POTENTIAL_FILE_NAME GTH_POTENTIALS",
             "    UKS T", f"    MULTIPLICITY {cell_mult}"]
    if relax:
        lines.append(f"    RELAX_MULTIPLICITY {RELAX_TOLERANCE:.1E}")
    if KPOINTS[kpoints]:
        lines += ["    &KPOINTS", (KPOINTS[kpoints] + extra_kp).rstrip("\n"), "    &END KPOINTS"]
    lines += ["    &MGRID", "      CUTOFF 400", "      REL_CUTOFF 50", "    &END MGRID",
              "    &QS", "      EPS_DEFAULT 1.0E-12", "    &END QS",
              "    &SCF", "      SCF_GUESS ATOMIC", "      MAX_SCF 200", "      EPS_SCF 1.0E-7",
              f"      ADDED_MOS {added*ncell} {added*ncell}", "      IGNORE_CONVERGENCE_FAILURE T",
              "      &DIAGONALIZATION", "        ALGORITHM STANDARD", "      &END DIAGONALIZATION",
              "      &MIXING", "        METHOD BROYDEN_MIXING", "        ALPHA 0.2", "        BETA 0.5",
              "      &END MIXING"]
    if smear:
        lines += ["      &SMEAR ON", "        METHOD FERMI_DIRAC", "        ELECTRONIC_TEMPERATURE [K] 1000"]
        if fixed_moment is not None:
            lines.append(f"        FIXED_MAGNETIC_MOMENT {fixed_moment}")
        lines.append("      &END SMEAR")
    lines += ["      &PRINT", "        &RESTART OFF", "        &END RESTART", "      &END PRINT",
              "    &END SCF", "    &XC", "      &XC_FUNCTIONAL PBE", "      &END XC_FUNCTIONAL", "    &END XC",
              "  &END DFT", "  &SUBSYS", "    &CELL"]
    for label, v in zip("ABC", vectors):
        lines.append(f"      {label} " + " ".join(f"{n*x:.8f}" for x in v))
    lines += ["    &END CELL", "    &COORD", "      SCALED"]
    for shift in itertools.product(range(n), repeat=3):
        for element, *frac in atoms:
            lines.append(f"      {element} " + " ".join(f"{(f + s)/n:.10f}" for f, s in zip(frac, shift)))
    lines.append("    &END COORD")
    for element in dict.fromkeys(a[0] for a in atoms):
        lines += [f"    &KIND {element}", f"      BASIS_SET DZVP-MOLOPT-SR-GTH-q{VALENCE[element]}",
                  f"      POTENTIAL GTH-PBE-q{VALENCE[element]}", "    &END KIND"]
    lines += ["  &END SUBSYS", "&END FORCE_EVAL", ""]
    with open(os.path.join(OUT, name + ".inp"), "w") as f:
        f.write("\n".join(lines))


def main():
    os.makedirs(OUT, exist_ok=True)
    runs = []

    def add(name, ranks=1, **kw):
        write(name, **kw)
        runs.append((name, ranks))

    for system, (_, _, starts, _) in SYSTEMS.items():
        for mult in starts:
            # RELAX_MULTIPLICITY without smearing: every k-point setup and the two references without k-points
            for kp in KPOINTS:
                add(f"{system}_m{mult}_{kp}_relax", system=system, mult=mult, kpoints=kp, relax=True, smear=False)
            # the same with a fixed multiplicity: must stay identical in all digits
            for kp in ("nokp", "gamma", "k222_full", "k222_symmetry"):
                add(f"{system}_m{mult}_{kp}_fixed", system=system, mult=mult, kpoints=kp, relax=False, smear=False)
            # Fermi-Dirac smearing with and without RELAX_MULTIPLICITY
            for kp, relax in itertools.product(("nokp", "gamma", "k222_symmetry"), (True, False)):
                add(f"{system}_m{mult}_{kp}_smear_{'relax' if relax else 'fixed'}", system=system, mult=mult,
                    kpoints=kp, relax=relax, smear=True)
        # two MPI ranks: one group for all k-points, and one group per rank
        low = starts[0]
        for size in (2, 1):
            add(f"{system}_m{low}_k222_symmetry_relax_2ranks_groupsize{size}", ranks=2, system=system, mult=low,
                kpoints="k222_symmetry", relax=True, smear=False, extra_kp=f"      PARALLEL_GROUP_SIZE {size}\n")
    # smearing with separate Fermi levels (FIXED_MAGNETIC_MOMENT -1) and RELAX_MULTIPLICITY
    for system in ("O2", "Fe"):
        for kp in ("nokp", "gamma"):
            add(f"{system}_m1_{kp}_smear_moment-1_relax", system=system, mult=1, kpoints=kp, relax=True, smear=True,
                fixed_moment=-1)
    # scan over fixed multiplicities at the Gamma point
    for system, mults in {"O2": (1, 3, 5), "CH3": (2, 4), "H2O": (1, 3), "Fe": (1, 3, 5, 7, 9),
                          "Ni": (1, 3, 5, 7, 9), "MnO": (2, 4, 6, 8), "Si": (1, 3), "Al": (1, 3)}.items():
        for mult in mults:
            name = f"{system}_m{mult}_gamma_fixed"
            if name not in [r[0] for r in runs]:
                add(name, system=system, mult=mult, kpoints="gamma", relax=False, smear=False)
    with open(os.path.join(HERE, "runs.txt"), "w") as f:
        f.writelines(f"{name} {ranks}\n" for name, ranks in runs)
    print(len(runs), "runs")


if __name__ == "__main__":
    main()
