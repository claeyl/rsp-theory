import math

def distance(p1: tuple[int, int], p2: tuple[int, int]) -> float:
    return math.sqrt(
        (p2[0] - p1[0]) ** 2 +
        (p2[1] - p1[1]) ** 2
    )

def closest_pair_crossed(points: list[tuple[int, int]], min_closest: float, l: int, m: int, r: int) -> float:
    x_center = (points[m + 1][0] + points[m][0]) // 2

def closest_pair_recursive(points: list[tuple[int, int]], l: int, r: int) -> float:
    if (r - l) == 1:
        return distance(points[l], points[r])

    m = l + (r - l) // 2

    left_closest = closest_pair_recursive(points, l, m)
    right_closest = closest_pair_recursive(points, m + 1, r)

    min_closest = min(left_closest, right_closest)

    cross_closest = closest_pair_crossed(points, min_closest, l, m , r)

    return min(left_closest, right_closest, cross_closest)


def closest_pair(points: list[tuple[int, int]]) -> float:
    # this should sort by the first elem in the tuple
    points.sort()

    if len(points) < 2:
        raise ValueError('Need at least 2 points to compute closest distance')

    return closest_pair_recursive(points, 0, len(points) - 1)
