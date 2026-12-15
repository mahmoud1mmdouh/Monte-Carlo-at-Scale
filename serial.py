"""Serial baseline for the distributed Monte Carlo project."""

from __future__ import annotations

import argparse
from time import perf_counter

from monte_carlo import print_results, sample_counts


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=1_000_000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    start = perf_counter()
    counts = sample_counts(args.samples, args.seed)
    elapsed = perf_counter() - start
    print_results(counts, elapsed, ranks=1)


if __name__ == "__main__":
    main()
