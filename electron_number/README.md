# RELAX_MULTIPLICITY with k-points: number of electrons

Second pull request: when no common energy level of both spins gives the right number of electrons, the start multiplicity is
used in this SCF step; if this is still so in the converged SCF, the run stops and recommends `SCF%SMEAR`.

`H_chain_<a>`: chain of H atoms with the distance a in Å (cell 5 x 5 x a Å, periodic), one electron per cell, 3 k-points along the chain
with symmetry (weights 1/3 and 2/3), PBE, DZVP-MOLOPT-SR-GTH-q1, at most 100 SCF steps.
`NH_opposite_spin_<d>`: N and H atom at the distance d in Å with opposite start spins, Γ point; `_nokp`: without `&KPOINTS`.

| run | before: SCF steps | before: electrons in the last step | before: energy (Hartree) | after: SCF steps | after: electrons in the last step | after: energy (Hartree) |
|---|---|---|---|---|---|---|
| H_chain_1.0 | not converged | 1.172 | -0.193693 | 10 | 1.000 | stops with the error message |
| H_chain_1.1 | not converged | 1.331 | -0.433112 | 10 | 1.000 | stops with the error message |
| H_chain_1.2 | 10 | 1.000 | -0.405609 | 10 | 1.000 | -0.405609 |
| H_chain_1.3 | 10 | 1.000 | -0.428552 | 10 | 1.000 | -0.428552 |
| H_chain_1.4 | 10 | 1.000 | -0.444110 | 10 | 1.000 | -0.444110 |
| H_chain_1.5 | 10 | 1.000 | -0.454720 | 10 | 1.000 | -0.454720 |
| H_chain_2.0 | 10 | 1.000 | -0.471950 | 10 | 1.000 | -0.471950 |
| H_chain_2.5 | 10 | 1.000 | -0.470868 | 10 | 1.000 | -0.470868 |
| H_chain_3.0 | 8 | 1.000 | -0.467818 | 8 | 1.000 | -0.467818 |
| NH_opposite_spin_2.5 | 32 | 6.000 | -10.250884 | 32 | 6.000 | -10.250884 |
| NH_opposite_spin_2.5_nokp | 59 | 6.000 | -10.215642 | 59 | 6.000 | -10.215642 |
| NH_opposite_spin_3.0 | 33 | 6.000 | -10.240261 | 33 | 6.000 | -10.240261 |
| NH_opposite_spin_3.0_nokp | not converged | 6.000 | -10.204463 | not converged | 6.000 | -10.204463 |

"Before" is CP2K with the first pull request, "after" with the second one. The number of electrons is that of the mixed density
on the grid. All runs with one MPI rank: `INPUTS=electron_number/inputs ../run_all.sh`.
