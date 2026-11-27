"""Exact rational checks for the two-sided determinant multiplier in section 11.11."""

from fractions import Fraction
from math import prod
from random import Random


def check_equal(actual, expected, label):
    if actual != expected:
        raise ArithmeticError(f"{label}: expected {expected}, got {actual}")


def identity(size):
    return [[Fraction(i == j) for j in range(size)] for i in range(size)]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def multiply(left, right):
    if len(left[0]) != len(right):
        raise ValueError("Matrix product has incompatible inner dimensions.")
    columns = transpose(right)
    return [[sum(a * b for a, b in zip(row, col)) for col in columns] for row in left]


def block_diagonal(left, right):
    return (
        [row + [0] * len(right) for row in left]
        + [[0] * len(left) + row for row in right]
    )


def determinant(matrix):
    rows = [row[:] for row in matrix]
    result = Fraction(1)
    for i in range(len(rows)):
        pivot_row = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot_row is None:
            return Fraction(0)
        if pivot_row != i:
            rows[i], rows[pivot_row] = rows[pivot_row], rows[i]
            result = -result
        pivot = rows[i][i]
        result *= pivot
        for j in range(i + 1, len(rows)):
            ratio = rows[j][i] / pivot
            rows[j] = [x - ratio * y for x, y in zip(rows[j], rows[i])]
    return result


def inverse(matrix):
    size = len(matrix)
    rows = [row + unit_row for row, unit_row in zip(matrix, identity(size))]
    for i in range(size):
        pivot_row = next(j for j in range(i, size) if rows[j][i])
        rows[i], rows[pivot_row] = rows[pivot_row], rows[i]
        pivot = rows[i][i]
        rows[i] = [x / pivot for x in rows[i]]
        for j in range(size):
            if j != i:
                factor = rows[j][i]
                rows[j] = [x - factor * y for x, y in zip(rows[j], rows[i])]
    return [row[size:] for row in rows]


def rational_matrix(rng, height, width):
    return [
        [Fraction(rng.randrange(-3, 4), rng.randrange(1, 4)) for _ in range(width)]
        for _ in range(height)
    ]


def random_transport(rng, size):
    while True:
        matrix = rational_matrix(rng, size, size)
        if determinant(matrix) and any(
            matrix[i][j] for i in range(size) for j in range(size) if i != j
        ):
            return matrix


def stack(fixed_rows, first_columns, variables):
    # The fixed rows already have the full width of the stacked matrix.
    return fixed_rows + [y + x for y, x in zip(first_columns, variables)]


def matched_det(matrix, column_order):
    return determinant([[row[i] for i in column_order] for row in matrix])


def first_column_coefficients(fixed_rows, variables, column_order):
    # With a single distinguished column, the determinant is affine in its
    # variable entries. Evaluation at 0 and at unit vectors gives the exact
    # constant and linear coefficients, including when the stack is singular.
    rank = len(variables)
    zero_column = [[Fraction(0)] for _ in range(rank)]
    constant = matched_det(stack(fixed_rows, zero_column, variables), column_order)
    coefficients = []
    for i in range(rank):
        unit_column = [[Fraction(j == i)] for j in range(rank)]
        value = matched_det(stack(fixed_rows, unit_column, variables), column_order)
        coefficients.append([value - constant])
    return constant, coefficients


def valuation(nonzero_rational, prime):
    def order(positive_integer):
        exponent = 0
        while positive_integer % prime == 0:
            positive_integer //= prime
            exponent += 1
        return exponent

    if not nonzero_rational:
        raise ValueError("Only nonzero scalars have finite valuation.")
    return order(abs(nonzero_rational.numerator)) - order(nonzero_rational.denominator)


def run():
    rng = Random(1111293)
    stacks = singular = coefficient_checks = weighted_checks = valuation_checks = 0
    # These are small examples of the block identity, independent of the
    # asymptotic rank and level choices in the full argument.
    dimensions = [(2, 3, 2, 1), (4, 3, 1, 2), (3, 4, 2, 1), (5, 3, 1, 3)]
    for h_rank, l_rank, top_rows, first_width in dimensions:
        size = top_rows + h_rank
        check_equal(size, first_width + l_rank, "stack is square")
        examples = []
        for trial in range(12):
            delta_h = random_transport(rng, h_rank)
            delta_l = random_transport(rng, l_rank)
            h_inverse = inverse(delta_h)
            left = transpose(h_inverse)
            right = transpose(delta_l)
            left_padded = block_diagonal(identity(top_rows), left)
            right_padded = block_diagonal(identity(first_width), right)

            first = rational_matrix(rng, h_rank, first_width)
            variables = rational_matrix(rng, h_rank, l_rank)
            fixed = rational_matrix(rng, top_rows, size)
            if trial == 0:
                fixed[0] = [Fraction(0)] * size
            column_order = list(range(size))
            rng.shuffle(column_order)

            original = stack(fixed, first, variables)
            new_fixed = multiply(fixed, right_padded)
            new_variables = multiply(multiply(left, variables), right)
            transformed = stack(new_fixed, multiply(left, first), new_variables)
            padded = multiply(multiply(left_padded, original), right_padded)
            check_equal(transformed, padded, "two-sided transformation entry by entry")

            before = matched_det(original, column_order)
            after = matched_det(transformed, column_order)
            scalar = determinant(delta_l) / determinant(delta_h)
            check_equal(after, scalar * before, "determinant multiplier")
            examples.append((before, after, scalar))
            stacks += 1
            singular += before == 0

            if first_width == 1:
                constant, coefficients = first_column_coefficients(fixed, variables, column_order)
                new_constant, new_coefficients = first_column_coefficients(
                    new_fixed, new_variables, column_order
                )
                check_equal(new_constant, scalar * constant, "constant term")
                check_equal(
                    multiply(h_inverse, new_coefficients),
                    [[scalar * x] for [x] in coefficients],
                    "first-column linear coefficients",
                )
                coefficient_checks += 1

        for i in range(0, len(examples), 3):
            places = examples[i:i + 3]
            for exponents in [(0, 0, 0), (0, 1, 3), (2, 0, 1), (3, 2, 1)]:
                weighted = list(zip(places, exponents))
                multiplier = prod(scalar**s for (_, _, scalar), s in weighted)
                reciprocal_weight = prod(scalar**(-s) for (_, _, scalar), s in weighted)
                check_equal(
                    prod(after**s for (_, after, _), s in weighted),
                    multiplier * prod(before**s for (before, _, _), s in weighted),
                    "product across three places",
                )
                check_equal(multiplier * reciprocal_weight, 1, "opposite weight cancels")
                weighted_checks += 1
                for prime in (2, 3, 5):
                    weight_order = sum(valuation(scalar**(-s), prime)
                                       for (_, _, scalar), s in weighted)
                    check_equal(valuation(multiplier, prime) + weight_order, 0, "valuation")
                    valuation_checks += 1

    print(f"Passed {stacks} stacked identities, including {singular} singular stacks.")
    print(f"Passed {coefficient_checks} first-column coefficient checks.")
    print(f"Passed {weighted_checks} three-place weight checks and {valuation_checks} valuation checks.")


if __name__ == "__main__":
    run()
