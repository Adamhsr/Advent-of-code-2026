from sympy import Matrix
from re import split

with open('./Day_07/input.txt', 'r') as file:
    directions: list[list[str]] = [split(",| ", x) for x in file.read().split("\n")]

class equationIndexer:
    x: int
    y: int
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

markers: list[str] = []
equasion_matrix: list[list[int]] = []

def get_marker_index(marker: str, markers: list[str]=markers) -> equationIndexer:
    if marker in markers:
        return equationIndexer(markers.index(marker) * 2, markers.index(marker) * 2 + 1)
    markers += [marker]

# we have to get all vars before creating equasions so we know how many vars there are
for direction in directions:
    match direction:
        case [marker_a, "is", "at", _, _]:
            get_marker_index(marker_a)
        case [marker_a, "is", _, _, "from", marker_b]:
            get_marker_index(marker_a)
            get_marker_index(marker_b)
        case [marker_b, "is", "between", marker_a, "and", marker_c]:
            get_marker_index(marker_a)
            get_marker_index(marker_b)
            get_marker_index(marker_c)

# form of matrix entry: [x_1, y_1, x_2, y_2, ..., c]
# => x_1 * marker_1.x + y_1 * marker_1.y + ... = c

# index of the constant term in the matrix
constant_index: int = 2 * len(markers)

# create equasions (matrix entries)
for direction in directions:
    eq_x = [0] * (2 * len(markers) + 1)
    eq_y = [0] * (2 * len(markers) + 1)
    match direction:
        case [marker_a, "is", "at", x, y]:
            a = get_marker_index(marker_a)
            eq_x[a.x] = 1
            eq_x[constant_index] = int(x)

            eq_y[a.y] = 1
            eq_y[constant_index] = int(y)
        case [marker_a, "is", dx, dy, "from", marker_b]:
            a = get_marker_index(marker_a)
            b = get_marker_index(marker_b)
            # a + d = b
            # a - b + d = 0
            eq_x[a.x] = 1
            eq_x[b.x] = -1
            eq_x[constant_index] = int(dx)

            eq_y[a.y] = 1
            eq_y[b.y] = -1
            eq_y[constant_index] = int(dy)
        case [marker_b, "is", "between", marker_a, "and", marker_c]:
            a = get_marker_index(marker_a)
            b = get_marker_index(marker_b)
            c = get_marker_index(marker_c)
            # a + c = 2b
            # a - 2b + c= 0
            eq_x[a.x] = 1
            eq_x[b.x] = -2
            eq_x[c.x] = 1
        
            eq_y[a.y] = 1
            eq_y[b.y] = -2
            eq_y[c.y] = 1

    equasion_matrix += [eq_x]
    equasion_matrix += [eq_y]

solution = Matrix(equasion_matrix).rref()[0]

the_spot: equationIndexer = get_marker_index("X")
x: int
y: int
for row in solution.tolist():
    if row[the_spot.x] != 0:
        x = row[constant_index]
    if row[the_spot.y] != 0:
        y = row[constant_index]

print(f"{x},{y}")
