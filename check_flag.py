"""Check the signed flag-count identity using exact rational arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial, prod


def cycle_lengths(permutation):
    visited = set()
    lengths = []
    for start in range(len(permutation)):
        if start in visited:
            continue
        current = start
        length = 0
        while current not in visited:
            visited.add(current)
            length += 1
            current = permutation[current]
        lengths.append(length)
    return tuple(sorted(lengths))


def check():
    cases = 0
    for rank in range(8):
        signs_by_type = Counter()
        for permutation in permutations(range(rank)):
            inversions = sum(a > b for i, a in enumerate(permutation)
                             for b in permutation[i + 1:])
            signs_by_type[cycle_lengths(permutation)] += (-1) ** inversions

        for q in (2, 3, 4, 5):
            signed_sum = sum(
                Fraction(signs, prod(q**d - 1 for d in lengths))
                for lengths, signs in signs_by_type.items()
            )
            average = signed_sum * Fraction((q - 1)**rank, factorial(rank))
            flags = prod((q**m - 1) // (q - 1) for m in range(1, rank + 1))
            if average != Fraction(1, flags):
                raise ArithmeticError(f"q={q}, rank={rank}: {average} != 1/{flags}")
            cases += 1
    print(f"Passed {cases} exact checks (ranks 0-7; field sizes 2, 3, 4, 5).")


if __name__ == "__main__":
    check()
