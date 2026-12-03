from dataclasses import dataclass
from typing import Generic, TypeAlias, TypeVar

T = TypeVar("T")

@dataclass
class Link(Generic[T]):
    """A Link has a first value and the rest of the linked list."""
    
    first: T
    rest: "LinkedList[T]" = ()

LinkedList: TypeAlias = Link[T] | tuple[()]

#Q1
def sum_rec(s: LinkedList[int], k: int) -> int:
    """Return the sum of the first k elements in s.

    >>> a = Link(1, Link(6, Link(8)))
    >>> sum_rec(a, 2)
    7
    >>> sum_rec(a, 5)
    15
    >>> sum_rec((), 1)
    0
    """
    if k == 0 or not isinstance(s, Link):
        return 0
    else:
        return s.first + sum_rec(s.rest, k - 1)
    
def sum_iter(s: LinkedList[int], k: int) -> int:
    """Return the sum of the first k elements in s.

    >>> a = Link(1, Link(6, Link(8)))
    >>> sum_iter(a, 2)
    7
    >>> sum_iter(a, 5)
    15
    >>> sum_iter((), 1)
    0
    """

    total = 0
    while k != 0 and isinstance(s, Link):
        total += s.first
        s, k = s.rest, k - 1

    return total

# Q2
def print_every_other(s: LinkedList) -> None:
    """Print every other element of linked list s, starting with the first.

    >>> sentence = Link('I', Link('have', Link('love', Link('for', Link('Oski')))))
    >>> print_every_other(sentence)
    I
    love
    Oski
    >>> print_every_other(Link(1, Link(2, Link(3, Link(4)))))
    1
    3
    >>> print_every_other(Link(5))
    5
    >>> print_every_other(())
    """

    if not isinstance(s, Link):
        print("")
    elif s.rest == ():
        print(s.first)
    else:
        print(s.first)
        print_every_other(s.rest.rest)

# Q3
def linked_sum(s: LinkedList[int], total: int) -> int:
    """Return the number of combinations of elements in s that
    sum up to total.

    >>> # Four combinations: 1 1 1 1 , 1 1 2 , 1 3 , 2 2
    >>> linked_sum(Link(1, Link(2, Link(3, Link(5)))), 4)
    4
    >>> linked_sum(Link(2, Link(3, Link(5))), 1)
    0
    >>> # One combination: 2 3
    >>> linked_sum(Link(2, Link(4, Link(3))), 5)
    1
    """
    if total == 0:
        return 1
    elif total < 0 or not isinstance(s, Link):
        return 0
    else:
        with_first = linked_sum(s, total - s.first)
        without_first = linked_sum(s.rest, total)
        return with_first + without_first

