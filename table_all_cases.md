# Table of all test cases

Energies in Hartree per cell, magnetic moments (number of unpaired electrons) per cell.

## RELAX_MULTIPLICITY with k-points, without smearing

| run | reference without k-points: energy, moment | the current CP2K master | | this pull request | |
|---|---|---|---|---|---|
| O2_m1_gamma_relax | -31.92595, 2.000 | -31.91308, 0.000 | wrong | -31.92595, 2.000 | right |
| O2_m1_gamma_real_relax | -31.92595, 2.000 | -31.91308, 0.000 | wrong | -31.92595, 2.000 | right |
| O2_m1_k222_full_relax | -31.92742, 2.000 | -31.88194, -0.000 | wrong | -31.92769, 2.000 | right |
| O2_m1_k222_inversion_relax | -31.92742, 2.000 | -31.88194, -0.000 | wrong | -31.92769, 2.000 | right |
| O2_m1_k222_symmetry_relax | -31.92742, 2.000 | -31.88194, -0.000 | wrong | -31.92769, 2.000 | right |
| O2_m1_k222_symmetry_relax_2ranks_groupsize2 | -31.92742, 2.000 | -31.88194, 0.000 | wrong | -31.92769, 2.000 | right |
| O2_m1_k222_symmetry_relax_2ranks_groupsize1 | -31.92742, 2.000 | -31.88194, -0.000 | wrong | -31.92769, 2.000 | right |
| O2_m1_k222_real_relax | -31.92742, 2.000 | -31.88194, 0.000 | wrong | -31.92769, 2.000 | right |
| O2_m3_gamma_relax | -31.92595, 2.000 | -31.92595, 2.000 | right | -31.92595, 2.000 | right |
| O2_m3_gamma_real_relax | -31.92595, 2.000 | -31.92595, 2.000 | right | -31.92595, 2.000 | right |
| O2_m3_k222_full_relax | -31.92742, 2.000 | -31.92768, 2.000 | right | -31.92768, 2.000 | right |
| O2_m3_k222_inversion_relax | -31.92742, 2.000 | -31.92768, 2.000 | right | -31.92768, 2.000 | right |
| O2_m3_k222_symmetry_relax | -31.92742, 2.000 | -31.92768, 2.000 | right | -31.92768, 2.000 | right |
| O2_m3_k222_real_relax | -31.92742, 2.000 | -31.92768, 2.000 | right | -31.92768, 2.000 | right |
| O2_m5_gamma_relax | -31.92595, 2.000 | -31.40381, 4.000 | wrong | -31.92595, 2.000 | right |
| O2_m5_gamma_real_relax | -31.92595, 2.000 | -31.40381, 4.000 | wrong | -31.92595, 2.000 | right |
| O2_m5_k222_full_relax | -31.92742, 2.000 | -31.40111, 4.000 | wrong | -31.92768, 2.000 | right |
| O2_m5_k222_inversion_relax | -31.92742, 2.000 | -31.40111, 4.000 | wrong | -31.92768, 2.000 | right |
| O2_m5_k222_symmetry_relax | -31.92742, 2.000 | -31.40111, 4.000 | wrong | -31.92768, 2.000 | right |
| O2_m5_k222_real_relax | -31.92742, 2.000 | -31.40111, 4.000 | wrong | -31.92768, 2.000 | right |
| CH3_m2_gamma_relax | -7.39672, 1.000 | -7.39672, 1.000 | right | -7.39672, 1.000 | right |
| CH3_m2_gamma_real_relax | -7.39672, 1.000 | -7.39672, 1.000 | right | -7.39672, 1.000 | right |
| CH3_m2_k222_full_relax | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m2_k222_inversion_relax | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m2_k222_symmetry_relax | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m2_k222_symmetry_relax_2ranks_groupsize2 | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m2_k222_symmetry_relax_2ranks_groupsize1 | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m2_k222_real_relax | -7.40280, 1.000 | -7.40281, 1.000 | right | -7.40281, 1.000 | right |
| CH3_m4_gamma_relax | -7.39672, 1.000 | -6.94603, 3.000 | wrong | -7.39672, 1.000 | right |
| CH3_m4_gamma_real_relax | -7.39672, 1.000 | -6.94603, 3.000 | wrong | -7.39672, 1.000 | right |
| CH3_m4_k222_full_relax | -7.40280, 1.000 | -6.93484, 3.000 | wrong | -7.40280, 1.000 | right |
| CH3_m4_k222_inversion_relax | -7.40280, 1.000 | -6.93484, 3.000 | wrong | -7.40280, 1.000 | right |
| CH3_m4_k222_symmetry_relax | -7.40280, 1.000 | -6.93484, 3.000 | wrong | -7.40280, 1.000 | right |
| CH3_m4_k222_real_relax | -7.40280, 1.000 | -6.93484, 3.000 | wrong | -7.40280, 1.000 | right |
| H2O_m1_gamma_relax | -17.21721, -0.000 | -17.21721, -0.000 | right | -17.21721, -0.000 | right |
| H2O_m1_gamma_real_relax | -17.21721, -0.000 | -17.21721, 0.000 | right | -17.21721, 0.000 | right |
| H2O_m1_k222_full_relax | -17.21946, -0.000 | -17.21960, 0.000 | right | -17.21960, 0.000 | right |
| H2O_m1_k222_inversion_relax | -17.21946, -0.000 | -17.21960, 0.000 | right | -17.21960, 0.000 | right |
| H2O_m1_k222_symmetry_relax | -17.21946, -0.000 | -17.21960, 0.000 | right | -17.21960, 0.000 | right |
| H2O_m1_k222_symmetry_relax_2ranks_groupsize2 | -17.21946, -0.000 | -17.21960, 0.000 | right | -17.21960, 0.000 | right |
| H2O_m1_k222_symmetry_relax_2ranks_groupsize1 | -17.21946, -0.000 | -17.21960, 0.000 | right | -17.21960, 0.000 | right |
| H2O_m1_k222_real_relax | -17.21946, -0.000 | -17.21960, -0.000 | right | -17.21960, -0.000 | right |
| H2O_m3_gamma_relax | -17.21721, 0.000 | -16.87121, 2.000 | wrong | -17.21721, 0.000 | right |
| H2O_m3_gamma_real_relax | -17.21721, 0.000 | -16.87121, 2.000 | wrong | -17.21721, 0.000 | right |
| H2O_m3_k222_full_relax | -17.21947, 0.000 | -16.86366, 2.000 | wrong | -17.21960, -0.000 | right |
| H2O_m3_k222_inversion_relax | -17.21947, 0.000 | -16.86366, 2.000 | wrong | -17.21960, -0.000 | right |
| H2O_m3_k222_symmetry_relax | -17.21947, 0.000 | -16.86366, 2.000 | wrong | -17.21960, -0.000 | right |
| H2O_m3_k222_real_relax | -17.21947, 0.000 | -16.86366, 2.000 | wrong | -17.21960, 0.000 | right |
| Fe_m1_gamma_relax | -247.31919, -0.000 | -247.31919, 0.000 | right | -247.31919, 0.000 | right |
| Fe_m1_gamma_real_relax | -247.31919, -0.000 | -247.31919, 0.000 | right | -247.31919, 0.000 | right |
| Fe_m1_k222_full_relax | -247.05894, 4.000 (not converged) | -247.01864, -0.000 (not converged) | reference not converged | -247.06856, 4.500 (not converged) | reference not converged |
| Fe_m1_k222_inversion_relax | -247.05894, 4.000 (not converged) | -247.01864, -0.000 (not converged) | reference not converged | -247.06856, 4.500 (not converged) | reference not converged |
| Fe_m1_k222_symmetry_relax | -247.05894, 4.000 (not converged) | -247.12638, -0.000 (not converged) (31.899 electrons) | reference not converged | -245.72770, 1.750 (not converged) (31.761 electrons) | reference not converged |
| Fe_m1_k222_symmetry_relax_2ranks_groupsize2 | -247.05894, 4.000 (not converged) | -247.31717, 0.375 (not converged) (31.519 electrons) | reference not converged | -246.90890, -4.125 (not converged) (31.974 electrons) | reference not converged |
| Fe_m1_k222_symmetry_relax_2ranks_groupsize1 | -247.05894, 4.000 (not converged) | -246.95560, 0.250 (not converged) (31.859 electrons) | reference not converged | -248.58814, 4.125 (not converged) (32.006 electrons) | reference not converged |
| Fe_m1_k222_real_relax | -247.05894, 4.000 (not converged) | -247.01864, -0.000 (not converged) | reference not converged | -246.68303, 4.000 (not converged) | reference not converged |
| Fe_m5_gamma_relax | -247.33487, 4.000 | -247.33487, 4.000 | right | -247.33487, 4.000 | right |
| Fe_m5_gamma_real_relax | -247.33487, 4.000 | -247.33487, 4.000 | right | -247.33487, 4.000 | right |
| Fe_m5_k222_full_relax | -247.05132, 4.000 (not converged) | -245.83963, 4.000 (not converged) | reference not converged | -245.83963, 4.000 (not converged) | reference not converged |
| Fe_m5_k222_inversion_relax | -247.05132, 4.000 (not converged) | -245.83963, 4.000 (not converged) | reference not converged | -245.83963, 4.000 (not converged) | reference not converged |
| Fe_m5_k222_symmetry_relax | -247.05132, 4.000 (not converged) | -246.85385, 3.750 (not converged) (32.087 electrons) | reference not converged | -246.48297, 3.750 (not converged) (31.819 electrons) | reference not converged |
| Fe_m5_k222_real_relax | -247.05132, 4.000 (not converged) | -247.11491, 4.000 (not converged) | reference not converged | -247.11491, 4.000 (not converged) | reference not converged |
| Fe_m9_gamma_relax | -247.33487, 4.000 | -247.05577, 8.000 | wrong | -247.33995, 6.000 | other solution with lower energy |
| Fe_m9_gamma_real_relax | -247.33487, 4.000 | -247.05576, 8.000 | wrong | -247.33995, 6.000 | other solution with lower energy |
| Fe_m9_k222_full_relax | -247.07244, 7.250 | -246.99068, 8.000 | wrong | -247.07245, 7.250 | right |
| Fe_m9_k222_inversion_relax | -247.07244, 7.250 | -246.99068, 8.000 | wrong | -247.07245, 7.250 | right |
| Fe_m9_k222_symmetry_relax | -247.07244, 7.250 | -247.25079, 7.875 (not converged) (32.229 electrons) | not converged | -247.07239, 7.250 | right |
| Fe_m9_k222_real_relax | -247.07244, 7.250 | -246.99068, 8.000 | wrong | -247.07244, 7.250 | right |
| Ni_m1_gamma_relax | -676.90839, 6.000 (not converged) | -676.89594, 0.000 (not converged) | reference not converged | -676.91024, 6.000 | reference not converged |
| Ni_m1_gamma_real_relax | -676.90839, 6.000 (not converged) | -676.89103, -0.000 (not converged) | reference not converged | -676.91024, 6.000 | reference not converged |
| Ni_m1_k222_full_relax | -677.23255, 2.750 (not converged) | -677.21717, -0.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m1_k222_inversion_relax | -677.23255, 2.750 (not converged) | -677.21717, -0.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m1_k222_symmetry_relax | -677.23255, 2.750 (not converged) | -677.21706, 0.000 (not converged) | reference not converged | -676.20625, 1.500 (not converged) (72.077 electrons) | reference not converged |
| Ni_m1_k222_symmetry_relax_2ranks_groupsize2 | -677.23255, 2.750 (not converged) | -677.21717, -0.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m1_k222_symmetry_relax_2ranks_groupsize1 | -677.23255, 2.750 (not converged) | -677.21706, -0.000 | reference not converged | -677.23257, 2.750 (not converged) | reference not converged |
| Ni_m1_k222_real_relax | -677.23255, 2.750 (not converged) | -677.21717, 0.000 (not converged) | reference not converged | -677.23255, 2.750 (not converged) | reference not converged |
| Ni_m3_gamma_relax | -676.90695, 6.000 (not converged) | -676.59161, 2.000 (not converged) | reference not converged | -676.90697, 6.000 (not converged) | reference not converged |
| Ni_m3_gamma_real_relax | -676.90695, 6.000 (not converged) | -676.90324, 2.000 | reference not converged | -676.90932, 6.000 (not converged) | reference not converged |
| Ni_m3_k222_full_relax | -677.23256, 2.750 (not converged) | -677.22786, 2.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m3_k222_inversion_relax | -677.23256, 2.750 (not converged) | -677.22786, 2.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m3_k222_symmetry_relax | -677.23256, 2.750 (not converged) | -677.22785, 2.000 (not converged) | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m3_k222_real_relax | -677.23256, 2.750 (not converged) | -677.22786, 2.000 (not converged) | reference not converged | -677.23255, 2.750 (not converged) | reference not converged |
| Ni_m9_gamma_relax | -676.90855, 6.000 (not converged) | -676.90206, 8.000 | reference not converged | -676.91024, 6.000 | reference not converged |
| Ni_m9_gamma_real_relax | -676.90855, 6.000 (not converged) | -676.90206, 8.000 | reference not converged | -676.91024, 6.000 | reference not converged |
| Ni_m9_k222_full_relax | -677.23256, 2.750 (not converged) | -676.97941, 8.000 | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m9_k222_inversion_relax | -677.23256, 2.750 (not converged) | -676.97941, 8.000 | reference not converged | -677.23256, 2.750 (not converged) | reference not converged |
| Ni_m9_k222_symmetry_relax | -677.23256, 2.750 (not converged) | -677.61373, 8.375 (not converged) (71.954 electrons) | reference not converged | -677.23257, 2.750 (not converged) | reference not converged |
| Ni_m9_k222_real_relax | -677.23256, 2.750 (not converged) | -676.97941, 8.000 | reference not converged | -677.23255, 2.750 (not converged) | reference not converged |
| MnO_m2_gamma_relax | -120.03790, 5.000 (not converged) | -119.79517, 1.000 (not converged) | reference not converged | -120.36463, 5.000 (not converged) | reference not converged |
| MnO_m2_gamma_real_relax | -120.03790, 5.000 (not converged) | -119.79417, 1.000 (not converged) | reference not converged | -120.91906, 5.000 (not converged) | reference not converged |
| MnO_m2_k222_full_relax | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m2_k222_inversion_relax | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m2_k222_symmetry_relax | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m2_k222_symmetry_relax_2ranks_groupsize2 | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m2_k222_symmetry_relax_2ranks_groupsize1 | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m2_k222_real_relax | -120.16079, 4.250 (not converged) | -120.11213, 1.000 | reference not converged | -120.16179, 4.250 | reference not converged |
| MnO_m6_gamma_relax | -120.09851, 5.000 (not converged) | -120.09708, 5.000 (not converged) | reference not converged | -120.67299, 5.000 (not converged) | reference not converged |
| MnO_m6_gamma_real_relax | -120.09851, 5.000 (not converged) | -120.09885, 5.000 (not converged) | reference not converged | -121.37136, 5.000 (not converged) | reference not converged |
| MnO_m6_k222_full_relax | -120.16119, 4.250 (not converged) | -120.14744, 5.000 (not converged) | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m6_k222_inversion_relax | -120.16119, 4.250 (not converged) | -120.14744, 5.000 (not converged) | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m6_k222_symmetry_relax | -120.16119, 4.250 (not converged) | -120.14744, 5.000 (not converged) | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m6_k222_real_relax | -120.16119, 4.250 (not converged) | -120.14744, 5.000 (not converged) | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m8_gamma_relax | -120.11545, 5.000 (not converged) | -119.87648, 7.000 (not converged) | reference not converged | -120.81480, 5.000 (not converged) | reference not converged |
| MnO_m8_gamma_real_relax | -120.11545, 5.000 (not converged) | -119.87640, 7.000 (not converged) | reference not converged | -120.81480, 5.000 (not converged) | reference not converged |
| MnO_m8_k222_full_relax | -120.16480, 4.250 (not converged) | -119.86558, 7.000 | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m8_k222_inversion_relax | -120.16480, 4.250 (not converged) | -119.86558, 7.000 | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m8_k222_symmetry_relax | -120.16480, 4.250 (not converged) | -119.86558, 7.000 | reference not converged | -120.16178, 4.250 | reference not converged |
| MnO_m8_k222_real_relax | -120.16480, 4.250 (not converged) | -119.86558, 7.000 | reference not converged | -120.16178, 4.250 | reference not converged |
| Si_m1_gamma_relax | -7.24754, 0.000 | -7.24754, 0.000 | right | -7.24754, 0.000 | right |
| Si_m1_gamma_real_relax | -7.24754, 0.000 | -7.24754, -0.000 | right | -7.24754, -0.000 | right |
| Si_m1_k222_full_relax | -7.77868, -0.000 | -7.77869, 0.000 | right | -7.77869, 0.000 | right |
| Si_m1_k222_inversion_relax | -7.77868, -0.000 | -7.77869, 0.000 | right | -7.77869, 0.000 | right |
| Si_m1_k222_symmetry_relax | -7.77868, -0.000 | -7.77869, 0.000 | right | -7.77869, 0.000 | right |
| Si_m1_k222_symmetry_relax_2ranks_groupsize2 | -7.77868, -0.000 | -7.77869, 0.000 | right | -7.77869, 0.000 | right |
| Si_m1_k222_symmetry_relax_2ranks_groupsize1 | -7.77868, -0.000 | -7.77869, 0.000 | right | -7.77869, 0.000 | right |
| Si_m1_k222_real_relax | -7.77868, -0.000 | -7.77869, -0.000 | right | -7.77869, -0.000 | right |
| Si_m3_gamma_relax | -7.24754, -0.000 | -7.20541, 2.000 | wrong | -7.24754, -0.000 | right |
| Si_m3_gamma_real_relax | -7.24754, -0.000 | -7.20541, 2.000 | wrong | -7.24754, -0.000 | right |
| Si_m3_k222_full_relax | -7.77873, 0.000 | -7.73770, 2.000 | wrong | -7.77873, 0.000 | right |
| Si_m3_k222_inversion_relax | -7.77873, 0.000 | -7.73770, 2.000 | wrong | -7.77873, 0.000 | right |
| Si_m3_k222_symmetry_relax | -7.77873, 0.000 | -7.73770, 2.000 | wrong | -7.77873, 0.000 | right |
| Si_m3_k222_real_relax | -7.77873, 0.000 | -7.73770, 2.000 | wrong | -7.77873, -0.000 | right |
| Al_m1_gamma_relax | -8.04803, 2.000 | -8.04740, 0.000 | wrong | -8.04803, 2.000 | right |
| Al_m1_gamma_real_relax | -8.04803, 2.000 | -8.04740, -0.000 | wrong | -8.04803, 2.000 | right |
| Al_m1_k222_full_relax | -8.20806, 0.750 | -8.20488, 0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m1_k222_inversion_relax | -8.20806, 0.750 | -8.20488, 0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m1_k222_symmetry_relax | -8.20806, 0.750 | -8.20488, -0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m1_k222_symmetry_relax_2ranks_groupsize2 | -8.20806, 0.750 | -8.20488, -0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m1_k222_symmetry_relax_2ranks_groupsize1 | -8.20806, 0.750 | -8.20488, -0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m1_k222_real_relax | -8.20806, 0.750 | -8.20488, 0.000 (not converged) | not converged | -8.20806, 0.750 | right |
| Al_m3_gamma_relax | -8.04827, 2.000 | -8.04828, 2.000 | right | -8.04828, 2.000 | right |
| Al_m3_gamma_real_relax | -8.04827, 2.000 | -8.04828, 2.000 | right | -8.04828, 2.000 | right |
| Al_m3_k222_full_relax | -8.20806, 0.750 | -8.17389, 2.000 | wrong | -8.20806, 0.750 | right |
| Al_m3_k222_inversion_relax | -8.20806, 0.750 | -8.17389, 2.000 | wrong | -8.20806, 0.750 | right |
| Al_m3_k222_symmetry_relax | -8.20806, 0.750 | -7.95690, 1.500 (not converged) (11.994 electrons) | not converged | -8.20806, 0.750 | right |
| Al_m3_k222_real_relax | -8.20806, 0.750 | -8.17389, 2.000 | wrong | -8.20806, 0.750 | right |

## Runs that have to stay identical

| run | the current CP2K master: energy, moment | this pull request | |
|---|---|---|---|
| O2_m1_nokp_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m1_nokp_fixed | -31.91307, 0.000 | -31.91307, 0.000 | identical |
| O2_m1_gamma_fixed | -31.91308, 0.000 | -31.91308, 0.000 | identical |
| O2_m1_k222_full_fixed | -31.88194, -0.000 | -31.88194, -0.000 | identical |
| O2_m1_k222_symmetry_fixed | -31.88194, -0.000 | -31.88194, -0.000 | identical |
| O2_m1_nokp_smear_relax | -31.88807, -0.000 | -31.88807, -0.000 | identical |
| O2_m1_nokp_smear_fixed | -31.88807, -0.000 | -31.88807, -0.000 | identical |
| O2_m1_gamma_smear_relax | -31.88807, -0.000 | -31.88807, -0.000 | identical |
| O2_m1_gamma_smear_fixed | -31.88807, -0.000 | -31.88807, -0.000 | identical |
| O2_m1_k222_symmetry_smear_relax | -31.88992, 0.000 | -31.88992, 0.000 | identical |
| O2_m1_k222_symmetry_smear_fixed | -31.88992, 0.000 | -31.88992, 0.000 | identical |
| O2_m3_nokp_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_nokp_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_gamma_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_k222_full_fixed | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| O2_m3_k222_symmetry_fixed | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| O2_m3_nokp_smear_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_nokp_smear_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_gamma_smear_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_gamma_smear_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m3_k222_symmetry_smear_relax | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| O2_m3_k222_symmetry_smear_fixed | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| O2_m5_nokp_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m5_nokp_fixed | -31.40381, 4.000 | -31.40381, 4.000 | identical |
| O2_m5_gamma_fixed | -31.40381, 4.000 | -31.40381, 4.000 | identical |
| O2_m5_k222_full_fixed | -31.40111, 4.000 | -31.40111, 4.000 | identical |
| O2_m5_k222_symmetry_fixed | -31.40111, 4.000 | -31.40111, 4.000 | identical |
| O2_m5_nokp_smear_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m5_nokp_smear_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m5_gamma_smear_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m5_gamma_smear_fixed | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m5_k222_symmetry_smear_relax | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| O2_m5_k222_symmetry_smear_fixed | -31.92768, 2.000 | -31.92768, 2.000 | identical |
| CH3_m2_nokp_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_nokp_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_gamma_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_k222_full_fixed | -7.40281, 1.000 | -7.40281, 1.000 | identical |
| CH3_m2_k222_symmetry_fixed | -7.40281, 1.000 | -7.40281, 1.000 | identical |
| CH3_m2_nokp_smear_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_nokp_smear_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_gamma_smear_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_gamma_smear_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m2_k222_symmetry_smear_relax | -7.40281, 1.000 | -7.40281, 1.000 | identical |
| CH3_m2_k222_symmetry_smear_fixed | -7.40281, 1.000 | -7.40281, 1.000 | identical |
| CH3_m4_nokp_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m4_nokp_fixed | -6.94603, 3.000 | -6.94603, 3.000 | identical |
| CH3_m4_gamma_fixed | -6.94603, 3.000 | -6.94603, 3.000 | identical |
| CH3_m4_k222_full_fixed | -6.93484, 3.000 | -6.93484, 3.000 | identical |
| CH3_m4_k222_symmetry_fixed | -6.93484, 3.000 | -6.93484, 3.000 | identical |
| CH3_m4_nokp_smear_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m4_nokp_smear_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m4_gamma_smear_relax | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m4_gamma_smear_fixed | -7.39672, 1.000 | -7.39672, 1.000 | identical |
| CH3_m4_k222_symmetry_smear_relax | -7.40280, 1.000 | -7.40280, 1.000 | identical |
| CH3_m4_k222_symmetry_smear_fixed | -7.40280, 1.000 | -7.40280, 1.000 | identical |
| H2O_m1_nokp_relax | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_nokp_fixed | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_gamma_fixed | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_k222_full_fixed | -17.21960, 0.000 | -17.21960, 0.000 | identical |
| H2O_m1_k222_symmetry_fixed | -17.21960, 0.000 | -17.21960, 0.000 | identical |
| H2O_m1_nokp_smear_relax | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_nokp_smear_fixed | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_gamma_smear_relax | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_gamma_smear_fixed | -17.21721, -0.000 | -17.21721, -0.000 | identical |
| H2O_m1_k222_symmetry_smear_relax | -17.21960, 0.000 | -17.21960, 0.000 | identical |
| H2O_m1_k222_symmetry_smear_fixed | -17.21960, 0.000 | -17.21960, 0.000 | identical |
| H2O_m3_nokp_relax | -17.21721, 0.000 | -17.21721, 0.000 | identical |
| H2O_m3_nokp_fixed | -16.87121, 2.000 | -16.87121, 2.000 | identical |
| H2O_m3_gamma_fixed | -16.87121, 2.000 | -16.87121, 2.000 | identical |
| H2O_m3_k222_full_fixed | -16.86366, 2.000 | -16.86366, 2.000 | identical |
| H2O_m3_k222_symmetry_fixed | -16.86366, 2.000 | -16.86366, 2.000 | identical |
| H2O_m3_nokp_smear_relax | -17.21721, 0.000 | -17.21721, 0.000 | identical |
| H2O_m3_nokp_smear_fixed | -17.21721, 0.000 | -17.21721, 0.000 | identical |
| H2O_m3_gamma_smear_relax | -17.21721, 0.000 | -17.21721, 0.000 | identical |
| H2O_m3_gamma_smear_fixed | -17.21721, 0.000 | -17.21721, 0.000 | identical |
| H2O_m3_k222_symmetry_smear_relax | -17.21960, -0.000 | -17.21960, -0.000 | identical |
| H2O_m3_k222_symmetry_smear_fixed | -17.21960, -0.000 | -17.21960, -0.000 | identical |
| Fe_m1_nokp_relax | -247.31919, -0.000 | -247.31919, -0.000 | identical |
| Fe_m1_nokp_fixed | -247.31920, -0.000 | -247.31920, -0.000 | identical |
| Fe_m1_gamma_fixed | -247.31919, 0.000 | -247.31919, 0.000 | identical |
| Fe_m1_k222_full_fixed | -247.01864, -0.000 (not converged) | -247.01864, -0.000 (not converged) | identical |
| Fe_m1_k222_symmetry_fixed | -247.12638, -0.000 (not converged) (31.899 electrons) | -247.12638, -0.000 (not converged) (31.899 electrons) | identical |
| Fe_m1_nokp_smear_relax | -247.31933, -0.000 | -247.31933, -0.000 | identical |
| Fe_m1_nokp_smear_fixed | -247.31933, -0.000 | -247.31933, -0.000 | identical |
| Fe_m1_gamma_smear_relax | -247.31933, 0.000 | -247.31933, 0.000 | identical |
| Fe_m1_gamma_smear_fixed | -247.31933, 0.000 | -247.31933, 0.000 | identical |
| Fe_m1_k222_symmetry_smear_relax | -247.02287, -0.000 | -247.02287, -0.000 | identical |
| Fe_m1_k222_symmetry_smear_fixed | -247.02287, -0.000 | -247.02287, -0.000 | identical |
| Fe_m5_nokp_relax | -247.33487, 4.000 | -247.33487, 4.000 | identical |
| Fe_m5_nokp_fixed | -247.33487, 4.000 | -247.33487, 4.000 | identical |
| Fe_m5_gamma_fixed | -247.33487, 4.000 | -247.33487, 4.000 | identical |
| Fe_m5_k222_full_fixed | -245.83963, 4.000 (not converged) | -245.83963, 4.000 (not converged) | identical |
| Fe_m5_k222_symmetry_fixed | -246.85385, 3.750 (not converged) (32.087 electrons) | -246.85385, 3.750 (not converged) (32.087 electrons) | identical |
| Fe_m5_nokp_smear_relax | -247.33888, 4.002 | -247.33888, 4.002 | identical |
| Fe_m5_nokp_smear_fixed | -247.33888, 4.002 | -247.33888, 4.002 | identical |
| Fe_m5_gamma_smear_relax | -247.33888, 4.002 | -247.33888, 4.002 | identical |
| Fe_m5_gamma_smear_fixed | -247.33888, 4.002 | -247.33888, 4.002 | identical |
| Fe_m5_k222_symmetry_smear_relax | -247.06156, 4.073 | -247.06156, 4.073 | identical |
| Fe_m5_k222_symmetry_smear_fixed | -247.06156, 4.073 | -247.06156, 4.073 | identical |
| Fe_m9_nokp_relax | -247.33487, 4.000 | -247.33487, 4.000 | identical |
| Fe_m9_nokp_fixed | -247.05577, 8.000 | -247.05577, 8.000 | identical |
| Fe_m9_gamma_fixed | -247.05577, 8.000 | -247.05577, 8.000 | identical |
| Fe_m9_k222_full_fixed | -246.99068, 8.000 | -246.99068, 8.000 | identical |
| Fe_m9_k222_symmetry_fixed | -247.25079, 7.875 (not converged) (32.229 electrons) | -247.25079, 7.875 (not converged) (32.229 electrons) | identical |
| Fe_m9_nokp_smear_relax | -247.33524, 5.032 | -247.33524, 5.032 | identical |
| Fe_m9_nokp_smear_fixed | -247.33524, 5.032 | -247.33524, 5.032 | identical |
| Fe_m9_gamma_smear_relax | -247.33835, 5.998 | -247.33835, 5.998 | identical |
| Fe_m9_gamma_smear_fixed | -247.33835, 5.998 | -247.33835, 5.998 | identical |
| Fe_m9_k222_symmetry_smear_relax | -247.07322, 7.250 | -247.07322, 7.250 | identical |
| Fe_m9_k222_symmetry_smear_fixed | -247.07322, 7.250 | -247.07322, 7.250 | identical |
| Ni_m1_nokp_relax | -676.90839, 6.000 (not converged) | -676.90839, 6.000 (not converged) | identical |
| Ni_m1_nokp_fixed | -676.89196, 0.000 (not converged) | -676.89196, 0.000 (not converged) | identical |
| Ni_m1_gamma_fixed | -676.89594, 0.000 (not converged) | -676.89594, 0.000 (not converged) | identical |
| Ni_m1_k222_full_fixed | -677.21717, -0.000 (not converged) | -677.21717, -0.000 (not converged) | identical |
| Ni_m1_k222_symmetry_fixed | -677.21706, 0.000 (not converged) | -677.21706, 0.000 (not converged) | identical |
| Ni_m1_nokp_smear_relax | -676.88373, 0.000 | -676.88373, 0.000 | identical |
| Ni_m1_nokp_smear_fixed | -676.88373, 0.000 | -676.88373, 0.000 | identical |
| Ni_m1_gamma_smear_relax | -676.88372, 0.000 | -676.88372, 0.000 | identical |
| Ni_m1_gamma_smear_fixed | -676.88372, 0.000 | -676.88372, 0.000 | identical |
| Ni_m1_k222_symmetry_smear_relax | -677.22365, -0.000 | -677.22365, -0.000 | identical |
| Ni_m1_k222_symmetry_smear_fixed | -677.22365, -0.000 | -677.22365, -0.000 | identical |
| Ni_m3_nokp_relax | -676.90695, 6.000 (not converged) | -676.90695, 6.000 (not converged) | identical |
| Ni_m3_nokp_fixed | -676.90324, 2.000 | -676.90324, 2.000 | identical |
| Ni_m3_gamma_fixed | -676.59161, 2.000 (not converged) | -676.59161, 2.000 (not converged) | identical |
| Ni_m3_k222_full_fixed | -677.22786, 2.000 (not converged) | -677.22786, 2.000 (not converged) | identical |
| Ni_m3_k222_symmetry_fixed | -677.22785, 2.000 (not converged) | -677.22785, 2.000 (not converged) | identical |
| Ni_m3_nokp_smear_relax | -676.90639, 3.098 | -676.90639, 3.098 | identical |
| Ni_m3_nokp_smear_fixed | -676.90639, 3.098 | -676.90639, 3.098 | identical |
| Ni_m3_gamma_smear_relax | -676.90137, -2.003 (not converged) | -676.90137, -2.003 (not converged) | identical |
| Ni_m3_gamma_smear_fixed | -676.90137, -2.003 (not converged) | -676.90137, -2.003 (not converged) | identical |
| Ni_m3_k222_symmetry_smear_relax | -677.23389, 2.675 | -677.23389, 2.675 | identical |
| Ni_m3_k222_symmetry_smear_fixed | -677.23389, 2.675 | -677.23389, 2.675 | identical |
| Ni_m9_nokp_relax | -676.90855, 6.000 (not converged) | -676.90855, 6.000 (not converged) | identical |
| Ni_m9_nokp_fixed | -676.90206, 8.000 (not converged) | -676.90206, 8.000 (not converged) | identical |
| Ni_m9_gamma_fixed | -676.90206, 8.000 | -676.90206, 8.000 | identical |
| Ni_m9_k222_full_fixed | -676.97941, 8.000 | -676.97941, 8.000 | identical |
| Ni_m9_k222_symmetry_fixed | -677.61373, 8.375 (not converged) (71.954 electrons) | -677.61373, 8.375 (not converged) (71.954 electrons) | identical |
| Ni_m9_nokp_smear_relax | -676.90638, 3.098 | -676.90638, 3.098 | identical |
| Ni_m9_nokp_smear_fixed | -676.90638, 3.098 | -676.90638, 3.098 | identical |
| Ni_m9_gamma_smear_relax | -676.90638, 3.098 (not converged) | -676.90638, 3.098 (not converged) | identical |
| Ni_m9_gamma_smear_fixed | -676.90638, 3.098 (not converged) | -676.90638, 3.098 (not converged) | identical |
| Ni_m9_k222_symmetry_smear_relax | -677.23389, 2.675 | -677.23389, 2.675 | identical |
| Ni_m9_k222_symmetry_smear_fixed | -677.23389, 2.675 | -677.23389, 2.675 | identical |
| MnO_m2_nokp_relax | -120.03790, 5.000 (not converged) | -120.03790, 5.000 (not converged) | identical |
| MnO_m2_nokp_fixed | -119.79445, 1.000 (not converged) | -119.79445, 1.000 (not converged) | identical |
| MnO_m2_gamma_fixed | -119.79517, 1.000 (not converged) | -119.79517, 1.000 (not converged) | identical |
| MnO_m2_k222_full_fixed | -120.11213, 1.000 | -120.11213, 1.000 | identical |
| MnO_m2_k222_symmetry_fixed | -120.11213, 1.000 | -120.11213, 1.000 | identical |
| MnO_m2_nokp_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m2_nokp_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m2_gamma_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m2_gamma_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m2_k222_symmetry_smear_relax | -120.16379, 4.242 | -120.16379, 4.242 | identical |
| MnO_m2_k222_symmetry_smear_fixed | -120.16379, 4.242 | -120.16379, 4.242 | identical |
| MnO_m6_nokp_relax | -120.09851, 5.000 (not converged) | -120.09851, 5.000 (not converged) | identical |
| MnO_m6_nokp_fixed | -121.35000, 5.000 (not converged) | -121.35000, 5.000 (not converged) | identical |
| MnO_m6_gamma_fixed | -120.09708, 5.000 (not converged) | -120.09708, 5.000 (not converged) | identical |
| MnO_m6_k222_full_fixed | -120.14744, 5.000 (not converged) | -120.14744, 5.000 (not converged) | identical |
| MnO_m6_k222_symmetry_fixed | -120.14744, 5.000 (not converged) | -120.14744, 5.000 (not converged) | identical |
| MnO_m6_nokp_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m6_nokp_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m6_gamma_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m6_gamma_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m6_k222_symmetry_smear_relax | -120.16378, 4.242 | -120.16378, 4.242 | identical |
| MnO_m6_k222_symmetry_smear_fixed | -120.16378, 4.242 | -120.16378, 4.242 | identical |
| MnO_m8_nokp_relax | -120.11545, 5.000 (not converged) | -120.11545, 5.000 (not converged) | identical |
| MnO_m8_nokp_fixed | -119.87645, 7.000 | -119.87645, 7.000 | identical |
| MnO_m8_gamma_fixed | -119.87648, 7.000 (not converged) | -119.87648, 7.000 (not converged) | identical |
| MnO_m8_k222_full_fixed | -119.86558, 7.000 | -119.86558, 7.000 | identical |
| MnO_m8_k222_symmetry_fixed | -119.86558, 7.000 | -119.86558, 7.000 | identical |
| MnO_m8_nokp_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m8_nokp_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m8_gamma_smear_relax | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m8_gamma_smear_fixed | -119.88068, 4.985 | -119.88068, 4.985 | identical |
| MnO_m8_k222_symmetry_smear_relax | -120.16379, 4.242 | -120.16379, 4.242 | identical |
| MnO_m8_k222_symmetry_smear_fixed | -120.16379, 4.242 | -120.16379, 4.242 | identical |
| Si_m1_nokp_relax | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m1_nokp_fixed | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m1_gamma_fixed | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m1_k222_full_fixed | -7.77869, 0.000 | -7.77869, 0.000 | identical |
| Si_m1_k222_symmetry_fixed | -7.77869, 0.000 | -7.77869, 0.000 | identical |
| Si_m1_nokp_smear_relax | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m1_nokp_smear_fixed | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m1_gamma_smear_relax | -7.24754, -0.000 | -7.24754, -0.000 | identical |
| Si_m1_gamma_smear_fixed | -7.24754, -0.000 | -7.24754, -0.000 | identical |
| Si_m1_k222_symmetry_smear_relax | -7.77887, 0.000 | -7.77887, 0.000 | identical |
| Si_m1_k222_symmetry_smear_fixed | -7.77887, 0.000 | -7.77887, 0.000 | identical |
| Si_m3_nokp_relax | -7.24754, -0.000 | -7.24754, -0.000 | identical |
| Si_m3_nokp_fixed | -7.20541, 2.000 | -7.20541, 2.000 | identical |
| Si_m3_gamma_fixed | -7.20541, 2.000 | -7.20541, 2.000 | identical |
| Si_m3_k222_full_fixed | -7.73770, 2.000 | -7.73770, 2.000 | identical |
| Si_m3_k222_symmetry_fixed | -7.73770, 2.000 | -7.73770, 2.000 | identical |
| Si_m3_nokp_smear_relax | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m3_nokp_smear_fixed | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m3_gamma_smear_relax | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m3_gamma_smear_fixed | -7.24754, 0.000 | -7.24754, 0.000 | identical |
| Si_m3_k222_symmetry_smear_relax | -7.77886, -0.000 | -7.77886, -0.000 | identical |
| Si_m3_k222_symmetry_smear_fixed | -7.77886, -0.000 | -7.77886, -0.000 | identical |
| Al_m1_nokp_relax | -8.04803, 2.000 | -8.04803, 2.000 | identical |
| Al_m1_nokp_fixed | -8.05014, -0.000 | -8.05014, -0.000 | identical |
| Al_m1_gamma_fixed | -8.04740, 0.000 | -8.04740, 0.000 | identical |
| Al_m1_k222_full_fixed | -8.20488, 0.000 (not converged) | -8.20488, 0.000 (not converged) | identical |
| Al_m1_k222_symmetry_fixed | -8.20488, -0.000 (not converged) | -8.20488, -0.000 (not converged) | identical |
| Al_m1_nokp_smear_relax | -8.04069, -0.000 | -8.04069, -0.000 | identical |
| Al_m1_nokp_smear_fixed | -8.04069, -0.000 | -8.04069, -0.000 | identical |
| Al_m1_gamma_smear_relax | -8.04069, -0.000 | -8.04069, -0.000 | identical |
| Al_m1_gamma_smear_fixed | -8.04069, -0.000 | -8.04069, -0.000 | identical |
| Al_m1_k222_symmetry_smear_relax | -8.20821, -0.000 | -8.20821, -0.000 | identical |
| Al_m1_k222_symmetry_smear_fixed | -8.20821, -0.000 | -8.20821, -0.000 | identical |
| Al_m3_nokp_relax | -8.04827, 2.000 | -8.04827, 2.000 | identical |
| Al_m3_nokp_fixed | -8.04827, 2.000 | -8.04827, 2.000 | identical |
| Al_m3_gamma_fixed | -8.04828, 2.000 | -8.04828, 2.000 | identical |
| Al_m3_k222_full_fixed | -8.17389, 2.000 | -8.17389, 2.000 | identical |
| Al_m3_k222_symmetry_fixed | -7.95690, 1.500 (not converged) (11.994 electrons) | -7.95690, 1.500 (not converged) (11.994 electrons) | identical |
| Al_m3_nokp_smear_relax | -8.04999, 1.999 | -8.04999, 1.999 | identical |
| Al_m3_nokp_smear_fixed | -8.04999, 1.999 | -8.04999, 1.999 | identical |
| Al_m3_gamma_smear_relax | -8.04999, 1.999 | -8.04999, 1.999 | identical |
| Al_m3_gamma_smear_fixed | -8.04999, 1.999 | -8.04999, 1.999 | identical |
| Al_m3_k222_symmetry_smear_relax | -8.20847, 0.577 | -8.20847, 0.577 | identical |
| Al_m3_k222_symmetry_smear_fixed | -8.20847, 0.577 | -8.20847, 0.577 | identical |
| O2_m1_nokp_smear_moment-1_relax | -31.92595, 2.000 | -31.92595, 2.000 | identical |
| O2_m1_gamma_smear_moment-1_relax | -31.88807, -0.000 | -31.88807, -0.000 | identical |
| Fe_m1_nokp_smear_moment-1_relax | -247.31933, -0.000 | -247.31933, -0.000 | identical |
| Fe_m1_gamma_smear_moment-1_relax | -247.31933, 0.000 | -247.31933, 0.000 | identical |
| Fe_m3_gamma_fixed | -247.31489, 2.000 | -247.31489, 2.000 | identical |
| Fe_m7_gamma_fixed | -247.33995, 6.000 | -247.33995, 6.000 | identical |
| Ni_m5_gamma_fixed | -676.90887, 4.000 (not converged) | -676.90887, 4.000 (not converged) | identical |
| Ni_m7_gamma_fixed | -676.90932, 6.000 (not converged) | -676.90932, 6.000 (not converged) | identical |
| MnO_m4_gamma_fixed | -119.90671, 3.000 (not converged) | -119.90671, 3.000 (not converged) | identical |
