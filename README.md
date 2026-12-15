# Project 6: Distributed Monte Carlo Estimation

This project estimates two values with random sampling:

- **π**: sample points in the unit square and count the points inside the quarter circle. The estimate is `4 × hits / samples`.
- **An integral**: estimate `∫₀¹ e^(-x²) dx` by sampling points under the curve in the unit square. The estimate is `hits / samples`.

The serial program and the MPI program use the same calculations. MPI divides the requested sample count across ranks, computes local hit counts, and combines them with `MPI.Reduce`.

## Requirements

- Python 3.10 or newer
- `mpi4py` and an MPI implementation such as Open MPI or MPICH

The existing SCx61 cluster/container setup can be used if it already provides MPI and `mpi4py`.

## Run the serial baseline

```bash
python serial.py --samples 1000000 --seed 42
```

## Run with four MPI ranks

```bash
mpiexec -n 4 python distributed.py --samples 1000000 --seed 42
```

For the course's six-process Docker cluster, run inside `node0` from the shared `/home/student/work` directory:

```bash
mpirun --hostfile hostfile -n 6 python3 distributed.py --samples 1000000 --seed 42
```

Copy this project's files into the shared `work` directory first so every cluster node can read them.

The requested sample count is the total across all ranks. If it does not divide evenly, the first ranks receive one extra sample. Only rank 0 prints the final result.

## Compare performance

Run both commands with the same sample count and seed. Record the elapsed times and estimates. Calculate:

```text
speedup = serial time / MPI time
parallel efficiency = speedup / number of MPI ranks
```

For a fair comparison, use the same machine/cluster allocation, repeat each run at least three times, and compare the median time. Small runs may be slower with MPI because process startup and communication have a fixed cost. Increase the sample count until computation takes much longer than startup.

The serial and parallel estimates are Monte Carlo approximations, so they will not be bit-for-bit identical. Compare each estimate to its known reference and compare absolute error:

- π reference: `math.pi`
- Integral reference: approximately `0.7468241328`

## What to point out in the demo

1. Run the serial baseline and show both estimates and elapsed time.
2. Run four MPI ranks and show the same output fields.
3. Explain that each rank receives a portion of the samples and calculates local hit counts.
4. Explain that `MPI.Reduce` sums the local counts; rank 0 computes and prints the estimates.
5. Show the timing table and discuss speedup, efficiency, and why small jobs can be slower in parallel.
6. Show the allocation issue and fix:

   ```bash
   python debugging_demo.py
   ```

   With 10 samples and 3 ranks, the naive floor-division approach allocates only 9 samples. The fixed splitter assigns `[4, 3, 3]`, so no samples are lost. This is a reproducible debugging example from reviewing the work-splitting logic; describe it that way rather than claiming it was an observed cluster failure.

## Code map

- `monte_carlo.py`: shared sampling logic and even work distribution.
- `serial.py`: serial reference run.
- `distributed.py`: MPI work split, reductions, and elapsed-time collection.
- `debugging_demo.py`: reproducible work-allocation bug and its correction.

## Discussion notes

**Short project explanation:**

> We implemented Monte Carlo estimation for π and for the integral of `e^(-x²)` from 0 to 1. In the serial baseline one process generates all random points. In the distributed version, MPI ranks generate separate portions of the points. Each rank returns local hit counts, MPI sums them, and rank 0 calculates the final estimates. We compare serial and parallel time, then discuss speedup, efficiency, approximation error, and communication overhead.

**Likely questions:**

- **Why does counting points estimate π?** The quarter circle has area `π/4` inside a square of area `1`; its area is approximated by the fraction of random points that land inside it.
- **Why does the integral use random points?** For a function between 0 and 1 on `[0,1]`, the area under its curve is the fraction of points in the unit square that fall below the curve.
- **What is distributed?** Independent sample generation and local hit counting. The final reduction combines the small integer counts.
- **Why might MPI be slower for a small sample count?** Starting processes and communicating results can cost more time than the small computation saves.
- **Can the answers differ between runs?** Yes. Random sampling has statistical error; more samples usually reduce the error, roughly in proportion to `1 / sqrt(N)`.
- **How do we check correctness?** Compare estimates with `math.pi` and the integral reference, confirm the total samples equal the requested count, and compare the MPI result with the serial baseline within expected sampling error.

## Team preparation

Every team member should be ready to explain the sampling method, work split, reduction, accuracy, timing method, and the reason parallel overhead matters. Rehearse the same demo flow so any member can answer questions about any file.

## Presentation files

- `Slides.pdf`: five-slide discussion deck using the team's recorded cluster results.
- `demo-video-script.md`: short narration and recording checklist for a real screen recording.
- Demo video: [Watch the SCx61 cluster demo](https://drive.google.com/file/d/1tppgNTkYbKWLT9HQiM3VUScSrSPSiSQx/view?usp=sharing)
- `results/demo-results.md`: readable summary of the recorded serial, MPI, and debugging outputs.
- `results/demo.log`: raw terminal session transcript from the cluster. The transcript ends with an `exit` typo after the successful runs; the recorded program outputs above it completed.
