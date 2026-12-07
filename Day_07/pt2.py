from sympy import *
from re import split

with open('./Day_07/input.txt', 'r') as file:
    directions = [split(",| ", x) for x in file.read().split("\n")]

var_positions = []
equasions = []

def init_var_position(marker, var_positions=var_positions):
    if marker not in var_positions:
        var_positions += [marker]

def get_var_position(marker, var_positions=var_positions):
    if marker in var_positions:
        return var_positions.index(marker)
    var_positions += [marker]


# get vars
for direction in directions:
    match direction:
        case [marker_a, "is", "at", _, _]:
            init_var_position(marker_a)
        case [marker_a, "is", _, _, "from", marker_b]:
            init_var_position(marker_a)
            init_var_position(marker_b)
        case [marker_b, "is", "between", marker_a, "and", marker_c]:
            init_var_position(marker_a)
            init_var_position(marker_b)
            init_var_position(marker_c)

constant_pos = (2 * len(var_positions) + 1) - 1

# create equasions
for direction in directions:
    eq_x = [0] * (2 * len(var_positions) + 1)
    eq_y = [0] * (2 * len(var_positions) + 1)
    match direction:
        case [marker_a, "is", "at", x, y]:
            a_pos = get_var_position(marker_a)
            eq_x[a_pos * 2] = 1
            eq_x[constant_pos] = int(x)

            eq_y[a_pos * 2 + 1] = 1
            eq_y[constant_pos] = int(y)
        case [marker_a, "is", dx, dy, "from", marker_b]:
            a_pos = get_var_position(marker_a)
            b_pos = get_var_position(marker_b)
            # a + d = b
            # a - b + d = 0
            eq_x[a_pos * 2] = 1
            eq_x[b_pos * 2] = -1
            eq_x[constant_pos] = int(dx)

            eq_y[a_pos * 2 + 1] = 1
            eq_y[b_pos * 2 + 1] = -1
            eq_y[constant_pos] = int(dy)
        case [marker_b, "is", "between", marker_a, "and", marker_c]:
            a_pos = get_var_position(marker_a)
            b_pos = get_var_position(marker_b)
            c_pos = get_var_position(marker_c)
            # a + c = 2b
            # a - 2b + c= 0
            eq_x[a_pos * 2] = 1
            eq_x[b_pos * 2] = -2
            eq_x[c_pos * 2] = 1
        
            eq_y[a_pos * 2 + 1] = 1
            eq_y[b_pos * 2 + 1] = -2
            eq_y[c_pos * 2 + 1] = 1

    equasions += [eq_x]
    equasions += [eq_y]

def pp(m, var_positions=var_positions):
    for row in m.tolist():
        printed = false
        for i in range(len(row) - 1):
            if (row[i] != 0):
                print(("+ " if not printed and row[i] > 0 else ""), (str(row[i]) if abs(row[i]) != 1 else ""), var_positions[i // 2], (".x " if i % 2 == 0 else ".y "), sep="", end="")
                printed = true
        print("=", row[-1])


m = Matrix(equasions)
solved = m.rref()

def get_position(marker, m = solved[0], var_positions=var_positions):
    pos = get_var_position(marker)
    x = False
    y = False
    for row in m.tolist():
        if row[pos * 2] != 0:
            x = row[-1]
        if row[pos * 2 + 1] != 0:
            y = row[-1]

    if x and y:
        return (x,y)
    else:
        return False

print(get_position("X"))