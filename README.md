# CP2K benchmark: RELAX_MULTIPLICITY with k-points

CP2K issue 4854, comment of 30 August.

## What is wrong

`FORCE_EVAL%DFT%RELAX_MULTIPLICITY` lets the SCF change the multiplicity: the electrons fill the lowest spin-up and
spin-down orbitals, whatever multiplicity the input starts from; spin-up orbitals are preferred when the energies differ by
less than the given tolerance. With `&KPOINTS` the keyword was accepted and ignored without a message: each spin kept the
number of electrons of the start multiplicity. With the fix both spins are filled up to one common energy level.

## Test set

Fixed before the runs; nothing was removed afterwards: 385 inputs (`make_inputs.py`, list in `runs.txt`). PBE, GTH
pseudopotentials, DZVP-MOLOPT-SR-GTH basis sets, Broyden mixing, at most 200 SCF steps.

- **Systems**: O₂ (triplet), CH₃ (doublet) and H₂O (singlet) in a periodic box, Fe (2 atoms), Ni (4 atoms), MnO
  (2 atoms, ferromagnetic order), Si (2 atoms), Al (4 atoms).
- **Start multiplicities**: 2 or 3 for each system, the right one and wrong ones.
- **k-points**: none; the Γ point with complex and with real orbitals; a 2x2x2 mesh with Γ as full grid, reduced by
  inversion, reduced by the crystal symmetry, and with real orbitals.
- **Occupations**: no smearing with and without `RELAX_MULTIPLICITY`; Fermi-Dirac smearing (1000 K) with and without it.
- Fixed multiplicities between the start values at the Γ point (scan of the ground state).
- 1 MPI rank; for the lowest start multiplicity also 2 ranks with one or two k-point groups.

## Reference and criteria

Without k-points CP2K follows `RELAX_MULTIPLICITY` already. The reference of a Γ-point run is therefore the run of the same cell
without `&KPOINTS`, and the reference of a 2x2x2 run is the 2x2x2 supercell without `&KPOINTS`, which contains the same
k-points; both with the same start multiplicity per cell and with `RELAX_MULTIPLICITY`.

A run is right when it converges, the magnetic moment agrees within 0.01 unpaired electrons per cell, and the energy agrees within
0.0002 Hartree (Γ point) or 0.001 Hartree per cell (2x2x2 mesh). The second value is larger because the real-space grid of
the supercell differs; it was raised from 0.0002 after the first O₂ results, where the runs that start with the right
multiplicity, and are the same in both versions, already differ from the supercell by 0.0003 Hartree. When the
reference does not converge within 200 steps, no judgement is possible; these runs are listed as such.

## Results (table of all test cases: `table_all_cases.md`)

| 136 runs with k-points and `RELAX_MULTIPLICITY`, no smearing | the current CP2K master | with the fix |
|---|---|---|
| right | 36 | 84 |
| wrong energy or moment | 42 | 0 |
| converges to another solution with lower energy (Fe, start multiplicity 9, Γ point) | 0 | 2 |
| not converged in 200 steps although the reference converges | 8 | 0 |
| reference not converged, no judgement possible (20 Ni, 20 MnO, 10 Fe) | 50 | 50 |

- The 36 right runs of the current CP2K master are those that start with the multiplicity at which the reference ends.
- The two other Fe runs end with 6 unpaired electrons, 5 mHartree below the reference run (4 unpaired electrons); the
  runs with fixed multiplicity 7 give the same energy.
- Fe, Ni and MnO without smearing are hard: most of these runs do not converge in 200 steps in either version. Ni on the
  mesh stops with 2.75 unpaired electrons per cell in the supercell and in 13 of 14 runs with the fix, but unconverged.
- Runs without `RELAX_MULTIPLICITY`, with smearing, or without k-points: 229 of 229 have the same energy, moment, number of
  electrons and number of SCF steps to all printed digits in both versions.

### Not solved by the fix

With k-points reduced by the crystal symmetry and without smearing, a metal can end with a wrong number of electrons, because a
level at a k-point and at all its equivalent k-points can only be filled together. Example: `Fe_m9_k222_symmetry_fixed` has 32.23
instead of 32 electrons on the current CP2K master, without a message. The fix does not change this; with
`RELAX_MULTIPLICITY` a warning now names it and recommends smearing. A second pull request keeps the right number of electrons with
`RELAX_MULTIPLICITY`: see [iron_and_nickel_oxide](iron_and_nickel_oxide/README.md) for FeO and NiO and [electron_number](electron_number/README.md)
for small test systems.

## Further checks (`inputs_further_checks/`, written after the first results)

- Forces and stress of O₂ with a stretched bond, singlet start with `RELAX_MULTIPLICITY` against the triplet start.
- O₂ without `ADDED_MOS`: the multiplicity cannot change; a warning says so, with and without k-points.

## Rerun

`python3 make_inputs.py`, `./run_all.sh <cp2k.psmp> <output folder> <parallel runs>`, `python3 make_table.py`.

Versions: the current CP2K master of 22 December 2026 (7a6585ea0a) and the same version with the fix (without its
last change, which only keeps k-points of weight zero out of a warning). All runs on AMD EPYC
processors, GCC 14.3. The account name and the scratch paths in the outputs were replaced by `user` and `/scratch/...`
(`neutral_paths.py`).
