"""Shared Monte Carlo calculations for the serial and MPI programs."""

from __future__ import annotations

import math
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Counts:
    samples: int
    pi_hits: int
    integral_hits: int


def split_samples(total: int, rank: int, size: int) -> int:
    """Return this rank's share, distributing any remainder to low ranks."""
    if total < 1:
        raise ValueError("samples must be at least 1")
    if size < 1 or not 0 <= rank < size:
        raise ValueError("rank and size do not describe a valid MPI rank")
    base, remainder = divmod(total, size)
    return base + (1 if rank < remainder else 0)


def sample_counts(samples: int, seed: int) -> Counts:
    """Count unit-square points inside a quarter circle and under exp(-x²)."""
    if samples < 0:
        raise ValueError("samples cannot be negative")
    if samples == 0:
        return Counts(0, 0, 0)

    rng = random.Random(seed)
    pi_hits = 0
    integral_hits = 0
    for _ in range(samples):
        x = rng.random()
        y = rng.random()
        if x * x + y * y <= 1.0:
            pi_hits += 1
        if y <= math.exp(-(x * x)):
            integral_hits += 1

    return Counts(samples, pi_hits, integral_hits)


def estimates(counts: Counts) -> tuple[float, float]:
    """Convert hit counts to the estimates for π and the integral."""
    return (
        4.0 * counts.pi_hits / counts.samples,
        counts.integral_hits / counts.samples,
    )


def print_results(counts: Counts, elapsed_seconds: float, ranks: int) -> None:
    pi_estimate, integral_estimate = estimates(counts)
    print(f"samples: {counts.samples}")
    print(f"ranks: {ranks}")
    print(f"pi estimate: {pi_estimate:.10f} (absolute error {abs(pi_estimate - math.pi):.10f})")
    print(
        "integral estimate: "
        f"{integral_estimate:.10f} "
        f"(absolute error {abs(integral_estimate - 0.7468241328):.10f})"
    )
    print(f"elapsed seconds: {elapsed_seconds:.6f}")
