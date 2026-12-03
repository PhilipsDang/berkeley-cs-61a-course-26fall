from dataclasses import dataclass

@dataclass
class Interval:
    """The range of possible values of an inexact quantity, from lower to upper."""
    lower: float
    upper: float

def add_interval(x: Interval, y: Interval) -> Interval:
    """Return an interval that contains the sum of any value in interval x and
    any value in interval y.

    >>> add_interval(Interval(-1, 2), Interval(4, 8))
    Interval(lower=3, upper=10)
    >>> add_interval(Interval(-3, -2), Interval(-1, 5))
    Interval(lower=-4, upper=3)
    """
    return Interval(x.lower + y.lower, x.upper + y.upper)

def mul_interval(x: Interval, y: Interval) -> Interval:
    """Return the interval that contains the product of any value in x and any
    value in y.

    >>> mul_interval(Interval(1, 2), Interval(3, 4))
    Interval(lower=3, upper=8)
    >>> mul_interval(Interval(1, 2), Interval(-4, -3))
    Interval(lower=-8, upper=-3)
    >>> mul_interval(Interval(2, 3), Interval(-1, 4))
    Interval(lower=-3, upper=12)
    >>> mul_interval(Interval(-2, -1), Interval(3, 4))
    Interval(lower=-8, upper=-3)
    >>> mul_interval(Interval(-2, -1), Interval(-4, -3))
    Interval(lower=3, upper=8)
    >>> mul_interval(Interval(-3, -2), Interval(-1, 5))
    Interval(lower=-15, upper=3)
    >>> mul_interval(Interval(-1, 2), Interval(4, 8))
    Interval(lower=-8, upper=16)
    >>> mul_interval(Interval(-1, 2), Interval(-4, -3))
    Interval(lower=-8, upper=4)
    >>> mul_interval(Interval(-1, 2), Interval(-3, 1))
    Interval(lower=-6, upper=3)
    >>> mul_interval(Interval(-3, 1), Interval(-1, 2))
    Interval(lower=-6, upper=3)
    >>> mul_interval(Interval(-1, 3), Interval(-2, 1))
    Interval(lower=-6, upper=3)
    """
    return Interval(
        min(x.lower * y.lower, x.lower * y.upper, x.upper * y.lower, x.upper * y.upper), 
        max(x.lower * y.lower, x.lower * y.upper, x.upper * y.lower, x.upper * y.upper))

def square_interval(x: Interval) -> Interval:
    """Return the smallest interval that contains the square of every value in x.

    >>> square_interval(Interval(2, 3))
    Interval(lower=4, upper=9)
    >>> square_interval(Interval(-3, -2))
    Interval(lower=4, upper=9)
    >>> square_interval(Interval(-1, 2))  # No square is negative
    Interval(lower=0, upper=4)
    >>> mul_interval(Interval(-1, 2), Interval(-1, 2))
    Interval(lower=-2, upper=4)
    >>> square_interval(Interval(-3, 1))
    Interval(lower=0, upper=9)
    """
    if 0 not in list(range(x.lower, x.upper + 1)):
        return mul_interval(x, x)
    else:
        return Interval(0, max(abs(x.lower), abs(x.upper)) ** 2)


