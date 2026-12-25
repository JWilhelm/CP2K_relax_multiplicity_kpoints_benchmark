# FeO and NiO without and with smearing

Test of the second pull request (RELAX_MULTIPLICITY with k-points: keep the number of electrons) with two real materials.
FeO (22 valence electrons per cell) and NiO (24), rock-salt structure, one formula unit per cell, ferromagnetic, lattice constants 4.33 and 4.18 Å,
PBE, DZVP-MOLOPT-SR-GTH, Γ-centred k-meshes with symmetry, `RELAX_MULTIPLICITY 1.0E-03`, at most 200 SCF steps, Broyden mixing.
`m1`, `m3`, `m5`: start multiplicity; `k333`: 3x3x3 mesh; `smear`: Fermi-Dirac smearing with 300 K.

"Before" is the current CP2K master of 25 December 2026, "after" the pull request. The number of electrons is that of the last SCF step.

| run | before: SCF steps | before: electrons | before: energy (eV) | after: SCF steps | after: electrons | after: energy (eV) |
|---|---|---|---|---|---|---|
| FeO_m1_k222 | 113 | 22.000 | -3797.29 | 113 | 22.000 | -3797.29 |
| FeO_m1_k222_smear | 17 | 22.000 | -3796.86 | 17 | 22.000 | -3796.86 |
| FeO_m1_k333 | 151 | 21.963 | -3799.01 | 138 | 22.000 | -3797.50 |
| FeO_m1_k333_smear | 13 | 22.000 | -3797.09 | 13 | 22.000 | -3797.09 |
| FeO_m1_k444 | not converged | 21.992 | -3796.47 | not converged | 22.000 | -3798.14 |
| FeO_m1_k444_smear | 11 | 22.000 | -3797.04 | 11 | 22.000 | -3797.04 |
| FeO_m3_k222 | 49 | 22.000 | -3797.88 | 49 | 22.000 | -3797.88 |
| FeO_m3_k222_smear | 36 | 22.000 | -3797.91 | 36 | 22.000 | -3797.91 |
| FeO_m3_k333 | not converged | 22.000 | -3797.51 | not converged | 22.000 | -3797.34 |
| FeO_m3_k333_smear | 133 | 22.000 | -3798.59 | 133 | 22.000 | -3798.59 |
| FeO_m3_k444 | 30 | 21.984 | -3798.87 | not converged | 22.000 | -3798.78 |
| FeO_m3_k444_smear | 22 | 22.000 | -3798.70 | 22 | 22.000 | -3798.70 |
| FeO_m5_k222 | 19 | 22.000 | -3798.16 | 19 | 22.000 | -3798.16 |
| FeO_m5_k222_smear | 19 | 22.000 | -3798.16 | 19 | 22.000 | -3798.16 |
| FeO_m5_k333 | 50 | 21.963 | -3799.01 | 147 | 22.000 | stops with the error message |
| FeO_m5_k333_smear | 39 | 22.000 | -3798.58 | 39 | 22.000 | -3798.58 |
| FeO_m5_k444 | 19 | 21.984 | -3798.87 | 115 | 22.000 | stops with the error message |
| FeO_m5_k444_smear | 18 | 22.000 | -3798.70 | 18 | 22.000 | -3798.70 |
| NiO_m1_k222 | 13 | 24.000 | -5042.77 | 13 | 24.000 | -5042.77 |
| NiO_m1_k222_smear | 13 | 24.000 | -5042.77 | 13 | 24.000 | -5042.77 |
| NiO_m1_k333 | 26 | 24.000 | -5042.57 | 26 | 24.000 | -5042.57 |
| NiO_m1_k333_smear | 12 | 24.000 | -5042.57 | 12 | 24.000 | -5042.57 |
| NiO_m1_k444 | 39 | 23.984 | -5042.87 | not converged | 24.000 | -5039.65 |
| NiO_m1_k444_smear | 16 | 24.000 | -5042.24 | 16 | 24.000 | -5042.24 |
| NiO_m3_k222 | 18 | 24.000 | -5042.77 | 18 | 24.000 | -5042.77 |
| NiO_m3_k222_smear | 18 | 24.000 | -5042.77 | 18 | 24.000 | -5042.77 |
| NiO_m3_k333 | not converged | 24.000 | -5042.58 | not converged | 24.000 | -5042.58 |
| NiO_m3_k333_smear | not converged | 24.000 | -5042.80 | not converged | 24.000 | -5042.80 |
| NiO_m3_k444 | 35 | 23.984 | -5042.87 | 25 | 24.000 | -5042.69 |
| NiO_m3_k444_smear | 56 | 24.000 | -5042.70 | 56 | 24.000 | -5042.70 |

Without smearing, 7 of the 15 runs end with a wrong number of electrons before, none after. With smearing, all 15 runs are the same before and after.
Runs that do not converge in 200 steps are listed as such; the pull request does not make them converge. All runs with one MPI rank:
`INPUTS=iron_and_nickel_oxide/inputs ../run_all.sh <cp2k.psmp> <output folder> <jobs> iron_and_nickel_oxide/runs.txt`.
