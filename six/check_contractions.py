"""Verify three multilinear determinant identities in characteristic two.

Every matrix argument ranges over the nine matrix units. An ordered pair
(a, b) denotes the map sending e_a to e_b and all other basis vectors to zero.
Only the Python standard library is required.
"""

from collections import Counter
from itertools import permutations, product


DIGITS = range(3)
CELLS = tuple(product(DIGITS, repeat=2))
UNITS = tuple(product(DIGITS, repeat=2))
GRIDS = tuple(product(permutations(DIGITS), repeat=3))


def coefficients(positions):
    """Count determinant terms before reducing their coefficients modulo two."""
    unmarked = tuple(cell for cell in CELLS if cell not in positions)
    counts = Counter()
    for rows in GRIDS:
        for columns in GRIDS:
            # Identity entries have the same input and output digit.
            if all(rows[i][j] == columns[j][i] for i, j in unmarked):
                key = tuple((rows[i][j], columns[j][i]) for i, j in positions)
                counts[key] += 1
    return counts


def trace(*word):
    """Read a product from right to left, imposing the cyclic trace condition."""
    return int(all(left[0] == right[1]
                   for left, right in zip(word, word[1:] + word[:1])))


def diagonal(x, y):
    return trace(x) * trace(y) + trace(x, y)


def staggered(x, z, y):
    return (trace(x, z, y) + trace(z, x, y)
            + trace(x, y) * trace(z) + trace(z, y) * trace(x))


def corner(x, z, y):
    # Expand tr((x + tr(x)I)(y + tr(y)I)z) in the given factor order.
    return (trace(x, y, z) + trace(x, z) * trace(y)
            + trace(y, z) * trace(x) + trace(x) * trace(y) * trace(z))


def check(positions, formula):
    counts = coefficients(positions)
    size = len(positions)
    checked = odd = 0
    for units in product(UNITS, repeat=size):
        actual = counts[units] % 2
        expected = formula(*units) % 2
        if actual != expected:
            raise ValueError((positions, units, actual, expected))
        checked += 1
        odd += actual

    # Reproduce the smaller table with independent coordinate covectors.
    small = [counts[tuple(enumerate(outputs))]
             for outputs in permutations(range(size))]
    print(f"{formula.__name__}  checked {checked}  odd {odd}  fillings {small}")


if __name__ == "__main__":
    check(((0, 0), (1, 1)), diagonal)
    check(((0, 0), (0, 1), (1, 2)), staggered)
    check(((0, 0), (0, 1), (1, 1)), corner)
