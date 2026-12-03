# Q1
# def paths(m: int, n: int) -> int:
#     """Return the number of paths from one corner of an
#     m by n grid to the opposite corner.

#     >>> paths(2, 2)
#     2
#     >>> paths(5, 7)
#     210
#     >>> paths(117, 1)
#     1
#     >>> paths(1, 157)
#     1
#     """
#     if m == 1 or n == 1:
#         return 1
#     else:
#         return paths(m - 1, n) + paths(m, n - 1)

# Q2
# def fit(total: int, n: int) -> bool:
#     """Return whether there are n positive perfect squares that sums to total.

#     >>> [fit(4, 1), fit(4, 2), fit(4, 3), fit(4, 4)]  # 1*(2*2) for n=1; 4*(1*1) for n=4
#     [True, False, False, True]
#     >>> [fit(12, n) for n in range(3, 8)]  # 3*(2*2), 3*(1*1)+3*3, 4*(1*1)+2*(2*2)
#     [True, True, False, True, False]
#     >>> [fit(32, 2), fit(32, 3), fit(32, 4), fit(32, 5)] # 2*(4*4), 3*(1*1)+2*2+5*5
#     [True, False, False, True]
#     """
#     def f(total, n, k):
#         if n * (k * k) == total:
#             return True
#         elif total < k * k:
#             return False
#         else:
#             return f(total, n, k + 1) or f(total - (k * k), n - 1, k)
#     return f(total, n, 1)

# Q3
def max_product(s: list[int]) -> int:
    """Return the maximum product of non-consecutive elements of s.

    >>> max_product([10, 3, 1, 9, 2])   # 10 * 9
    90
    >>> max_product([5, 10, 5, 10, 5])  # 5 * 5 * 5
    125
    >>> max_product([5, 10, 5, 10, 5, 10]) # 10 * 10 * 10
    1000
    >>> max_product([])                 # The product of no numbers is 1
    1
    """
    if s == []:
        return 1
    else:
        return max(s[0] * max_product(s[2:]), max_product(s[1:]))


    