# Q1

def has_path[T](t: Tree[T], p: list[T]) -> bool:
    """Return whether tree t has a path from the root with labels p.

    >>> u = Tree(5, [Tree(6), Tree(7)])
    >>> t = Tree(3, [Tree(4), u])
    >>> has_path(t, [5, 6])        # This path is not from the root of t
    False
    >>> has_path(u, [5, 6])        # This path is from the root of u
    True
    >>> has_path(t, [3, 5])        # This path does not go to a leaf, but that's ok
    True
    >>> has_path(t, [3, 5, 6])     # This path goes to a leaf
    True
    >>> has_path(t, [3, 4, 5, 6])  # There is no path with these labels
    False
    """
    if p == [t.label]:
        return True
    elif t.label != p[0]:
        return False
    else:
        test = False
        for b in t.branches:
            test = has_path(b, p[1:])
            if test:
                return True
        return False

# Q2

def find_path[T](t: Tree[T], x: T) -> list[T] | None:
    """Return a list of the labels along a path from the root of t to a node
    labeled x, or None if no node is labeled x.

    >>> u = Tree(5, [Tree(6), Tree(7)])
    >>> t = Tree(3, [Tree(4), u])
    >>> find_path(t, 5)
    [3, 5]
    >>> find_path(t, 4)
    [3, 4]
    >>> find_path(t, 6)
    [3, 5, 6]
    >>> find_path(u, 6)
    [5, 6]
    >>> print(find_path(t, 2))
    None
    """
    if t.label == x:
        return [x]
    for b in t.branches:
        path = find_path(b, x)
        if path:
            return [t.label] + path
    return None

# Q3

def only_paths(t: Tree[int], n: int) -> Tree[int] | None:
    """Return a tree with only the nodes of t along paths from the root to a leaf of t
    for which the node labels of the path sum to n. If no paths sum to n, return None.

    >>> print(only_paths(Tree(5, [Tree(2), Tree(1, [Tree(2)]), Tree(1, [Tree(1)])]), 7))
    5
      2
      1
        1
    >>> t = Tree(3, [Tree(4), Tree(1, [Tree(3, [Tree(2)]), Tree(2, [Tree(1)]), Tree(5), Tree(3)])])
    >>> print(only_paths(t, 7))
    3
      4
      1
        2
          1
        3
    >>> print(only_paths(t, 9))
    3
      1
        3
          2
        5
    >>> print(only_paths(t, 3))
    None
    """
    if is_leaf(t) and t.label == n:
        return t
    new_branches = [only_paths(b, n - t.label) for b in t.branches]
    if any(new_branches):
        return Tree(t.label, [b for b in new_branches if b is not None])