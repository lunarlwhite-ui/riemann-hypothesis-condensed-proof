"""Finite, exact regression examples for the mathematical edits in version 3."""

from fractions import Fraction
from itertools import product
from math import prod


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def split_tests():
    # Local toy model: A has exponent 4 but is not cyclic.
    group = list(product(range(4), range(2)))
    def pair(x, y):
        return (x[0] * y[0] + 2 * x[1] * y[1]) % 4
    def add(x, y):
        return ((x[0] + y[0]) % 4, (x[1] + y[1]) % 2)
    def annihilator(subgroup):
        return {y for y in group if all(pair(x, y) == 0 for x in subgroup)}
    for generators in product(group, repeat=2):
        image = {(0, 0)}
        for g in generators:
            for _ in range(4):
                image.update(add(x, g) for x in list(image))
        dual = annihilator(image)
        require(len(image) * len(dual) == len(group), "annihilator size")
        require(annihilator(dual) == image, "double annihilator")


def corrected_constants():
    # n(1,0)^(-1)e* in the three-dimensional split chart.
    half = Fraction(1, 2)
    n = ((1, -1, -half), (0, 1, 1), (0, 0, 1))
    inverse_image = (-half, -1, 1)
    require(tuple(sum(a*b for a,b in zip(row, inverse_image)) for row in n)
            == (0, 0, 1), "Heisenberg inverse")
    require(inverse_image[1] == -1, "middle-coordinate sign")

    # On W=<e1>, A(x1,x2)=x1+x2. Restricted Gram equality alone is insufficient.
    ambient = (1, 1)
    require((ambient[0], 0) == (1, 0) and ambient != (1, 0), "ambient return")
    # At modulus two the ordinary reduction forgets the quadratic sign.
    require(1 % 2 == (-1) % 2 and (1, 1) != (1, -1), "retained sign")

    # Product scope: the dependence on B is B^(6f), one sixth power per embedding.
    for f, b, B in product((1, 2, 5), (2, 10), (1, 3, 7)):
        require(prod((b*B**2)**3 for _ in range(f)) == (b*B**2)**(3*f),
                "frequency factors")
    # Bound for the sum over nonidentity columns in real dimension d.
    for d, size in product((2, 5, 12), (20, 35)):
        for exponent in (d+2, d+3):
            shell = 3**d * Fraction(2, size)**exponent / (1-Fraction(2)**(d-exponent))
            require(shell <= Fraction(16, 3*size**2) < Fraction(10, size), "shell budget")
    for s,t in product(range(1,7),repeat=2):
        require(-t*(2*s+t)-s*(s+t)+(s+t)*(s+2*t)==t*t, "squared finite exponent")


if __name__ == "__main__":
    split_tests()
    corrected_constants()
    print("Passed 64 finite-module annihilator cases and the sign, projection, weight and shell regressions.")
