"""MPI version of the distributed Monte Carlo project."""

from __future__ import annotations

import argparse
from time import perf_counter

from mpi4py import MPI

from monte_carlo import Counts, print_results, sample_counts, split_samples


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=1_000_000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("--samples must be at least 1")

    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    comm.Barrier()
    start = perf_counter()
    local_samples = split_samples(args.samples, rank, size)
    local = sample_counts(local_samples, args.seed + rank)

    total_samples = comm.reduce(local.samples, op=MPI.SUM, root=0)
    total_pi_hits = comm.reduce(local.pi_hits, op=MPI.SUM, root=0)
    total_integral_hits = comm.reduce(local.integral_hits, op=MPI.SUM, root=0)
    local_elapsed = perf_counter() - start
    elapsed = comm.allreduce(local_elapsed, op=MPI.MAX)

    if rank == 0:
        totals = Counts(total_samples, total_pi_hits, total_integral_hits)
        print_results(totals, elapsed, ranks=size)


if __name__ == "__main__":
    main()
