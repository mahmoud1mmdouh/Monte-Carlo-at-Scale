"""Reproduce and explain a sample-allocation bug, then show its fix."""

from monte_carlo import split_samples


def main() -> None:
    total_samples = 10
    ranks = 3

    # Buggy first attempt: floor division silently drops the remainder.
    old_local_counts = [total_samples // ranks for _ in range(ranks)]
    print(f"buggy allocation: {old_local_counts} (total={sum(old_local_counts)})")

    # Fixed allocation: split_samples assigns the remainder to the first ranks.
    fixed_local_counts = [split_samples(total_samples, rank, ranks) for rank in range(ranks)]
    print(f"fixed allocation: {fixed_local_counts} (total={sum(fixed_local_counts)})")
    print(f"expected total: {total_samples}")


if __name__ == "__main__":
    main()
