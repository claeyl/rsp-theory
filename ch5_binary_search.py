"""
Binary search on answer
If we have a sequence where it is:
    F F F F T T T
and our goal is to find the FIRST `True`
"""
def binary_search_first_true(arr: list[int], l: int, r: int) -> int:
    while l < r:
        m = l + (r - l) // 2

        if condition(m):
            r = m
        else:
            l = m + 1

    return l

"""
Binary search on answer
If we have a sequence where it is:
    T T T F F F F
and our goal is to find the LAST `True`
"""
def binary_search_last_true(arr: list[int], l: int, r: int) -> int:
    while l < r:
        m = l + (r - l + 1) // 2

    if condition(m):
        l = m
    else:
        r = m - 1

    return l

"""
Binary search on answer
If we have a sequence where it is:
    T T T F F F F
and our goal is to find the FIRST `False`

We can use the same template as `binary search first true`, but we just invert the condition func to check for False instead
"""
def binary_search_first_false(arr: list[int], l: int, r: int) -> int:
    while l < r:
        m = l + (r - l) // 2

        if not condition(m):
            r = m
        else:
            l = m + 1

    return l

"""
Binary search on answer
If we have a sequence where it is:
    F F F T T T T
and our goal is to find the LAST `False`
"""
def binary_search_last_false(arr: list[int], l: int, r: int) -> int:
    while l < r:
        m = l + (r - l + 1) // 2

        if not condition(m):
            l = m
        else:
            r = m - 1

    return l

# just a dummy helper
def condition(num: int) -> bool:
    return True