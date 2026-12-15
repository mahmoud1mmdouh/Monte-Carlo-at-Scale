# Captured demo results

The team ran these commands in the SCx61 Docker cluster with seed 42 and 1,000,000 samples.

| Run | Ranks | π estimate | Integral estimate | Elapsed time |
| --- | ---: | ---: | ---: | ---: |
| Serial | 1 | 3.140592 | 0.746612 | 0.200570 s |
| MPI | 6 | 3.139920 | 0.746702 | 0.089250 s |

- π reference: 3.141593
- Integral reference: approximately 0.746824
- Observed speedup: 2.25x
- Observed parallel efficiency: 37.5% across six ranks

These are from one run. Repeat both timings before presenting them as a stable performance benchmark. Monte Carlo estimates vary with the samples.

The debugging demo printed the naive allocation `[3, 3, 3]` for 10 samples over 3 ranks, totaling 9, and the corrected allocation `[4, 3, 3]`, totaling 10. This is a reproducible partition-logic issue, not a reported cluster failure.
