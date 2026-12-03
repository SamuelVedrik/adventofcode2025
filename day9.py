from itertools import combinations
from tqdm import tqdm

def get_inputs():
    with open("inputs/day9/real.txt") as f:
        inputs = f.read().split("\n")
        inputs = [tuple(int(x) for x in line.split(",")) for line in inputs]
    return inputs


def get_area(corner_a, corner_b):
    width = (max(corner_a[0], corner_b[0]) - min(corner_a[0], corner_b[0]) + 1)
    height = (max(corner_a[1], corner_b[1]) -  min(corner_a[1], corner_b[1]) + 1)
    return width * height

# def is_eligible(corner_a, corner_b, all_corners):

#     # for any two corners, there is always a path to that corner
#     # WOLOG let corner A be top left, corner B be bottom right
#     # Ineligibility rules:
#     # if any in path goes +x while Ay < current y < By, ineligible
#     # if any in path goes -y while current x < target, ineligible
    
#     # WOLOG let corner A be bottom left, corner B be top right
#     # if any in path goes -x while current y > target, ineligible

#     top_left_corner = corner_a = corner_a[0] == min(corner_a[0], corner_b[0])

#     # Check if any corners are inside the rectangle, non inclusive of borders
#     for other_corners in all_corners:
#         x, y = other_corners
#         if (min_x < x < max_x) and (min_y < y < max_y):
#             return False
#     return True 


def point_inside_shape(point, corners):
    # lets always go right
    # we find all pairs of points such that x is in range when we go right
    # then, we just check if the y value is between those pairs, if yes then it's an intersection
    # be careful to check straight lines too
    x, y = point
    num_intersections = 0

    for (x1, y1), (x2, y2) in zip(corners, [*corners[1:], corners[0]]):
        # 1. Check if point lies directly on a horizontal edge
        if y1 == y2 == y and min(x1, x2) <= x <= max(x1, x2):
            return True

        # 2. Check if point lies directly on a vertical edge
        if x1 == x2 == x and min(y1, y2) <= y <= max(y1, y2):
            return True

        # 3. Skip horizontal edges for ray casting (only vertical edges can cross a horizontal ray)
        if y1 == y2:
            continue

        # 4. Ray cast to the right: edge must be strictly to the right of x,
        # and y must fall within a half-open vertical interval to avoid double-counting vertices
        if x < x1 and ((y1 > y) != (y2 > y)):
            num_intersections += 1

    return num_intersections % 2 == 1

def edges_cut(minx, maxx, miny, maxy, all_corners):

    for (x1, y1), (x2, y2) in zip(all_corners, [*all_corners[1:], all_corners[0]]):
        # Vertical edge
        if x1 == x2:
            ey_min, ey_max = min(y1, y2), max(y1, y2)
            if minx < x1 < maxx and max(miny, ey_min) < min(maxy, ey_max):
                return True
        if y1 == y2:
            ex_min, ex_max = min(x1, x2), max(x1, x2)
            if miny < y1 < maxy and max(minx, ex_min) < min(maxx, ex_max):
                return True
    return False



def is_eligible(corner_a, corner_b, all_corners):
    minx, maxx = min(corner_a[0], corner_b[0]), max(corner_a[0], corner_b[0])
    miny, maxy = min(corner_a[1], corner_b[1]), max(corner_a[1], corner_b[1])

    tl, tr, bl, br = (minx, maxy), (maxx, maxy), (minx, miny), (maxx, miny)
    center = (minx + maxx)/2, (miny + maxy)/2
    for corner in [tl, tr, bl, br, center]:
        if not point_inside_shape(corner, all_corners):
            return False
    
    return not edges_cut(minx, maxx, miny, maxy, all_corners)


def part1():
    # naive part 1
    inputs = get_inputs()
    curr_max = -1
    for a, b in combinations(inputs, 2):
        area = get_area(a, b)
        if area > curr_max:
            curr_max = area
    print(curr_max)

def part2():
    # naive part 1
    inputs = get_inputs()
    curr_max = -1
    for a, b in tqdm(combinations(inputs, 2), total=(len(inputs) *(len(inputs)-1)/2)):
        if not is_eligible(a, b, inputs):
            continue
        area = get_area(a, b)
        if area > curr_max:
            curr_max = area
            # print(a, b)
    print(curr_max)


if __name__ == "__main__":
    # part1()
    part2()
    # is_eligible((9, 5), (2, 3), get_inputs())