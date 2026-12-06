from math import sqrt

with open('./Day_06/input.txt', 'r') as file:
    inp = [x.split("-") for x in file.read().split("\n")]

graph = {}
nodes = set()

for node_a, connected in inp:
    for node_b in connected.split(","):
        nodes.add(node_a)
        nodes.add(node_b)
        if graph.get(node_a):
            graph[node_a].append(node_b)
        else:
            graph[node_a] = [node_b]

        if graph.get(node_b):
            graph[node_b].append(node_a)
        else:
            graph[node_b] = [node_a]

corners = set(node for node in graph.keys() if len(graph[node]) == 2 )

edges = set(node for node in graph.keys() if len(graph[node]) == 3 )


side_length = 2 + (len(edges) // 4)
layout = [['?'] * side_length for _ in range(side_length)]

def print_layout():
    for row in layout:
        for char in row:
            print(char, ' ', end='')
        print()
        print()

# set initial corner
layout[0][0] = corners.pop()

# fill out grid
for y in range(side_length):
    for x in range(side_length):
        if x == y == 0:
            continue
        if y == 0 and x < side_length - 1:
            left = layout[y][x-1]
            possibilities = [edge for edge in edges if edge in graph[left]]
            # if len(possibilities) != 1:
            #     print_layout()
            #     print(possibilities)
            #     exit(0)

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        if y == 0 and x == side_length - 1:
            left = layout[y][x-1]
            possibilities = [corner for corner in corners if corner in graph[left]]
            if len(possibilities) != 1:
                print_layout()
                print(possibilities)
                exit(0)

            corners.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        if x == 0 and 0 < y < side_length - 1:
            top = layout[y - 1][x]
            
            possibilities = [edge for edge in edges if edge in graph[top]]
            if len(possibilities) != 1:
                print_layout()
                print(possibilities)
                exit(0)

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        if x == side_length - 1 and 0 < y < side_length - 1:
            top = layout[y - 1][x]
            
            possibilities = [edge for edge in edges if edge in graph[top]]
            if len(possibilities) != 1:
                print_layout()
                print(possibilities)
                exit(0)

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        if y == side_length - 1 and 0 < x < side_length - 1:
            left = layout[y][x-1]
            possibilities = [edge for edge in edges if edge in graph[left]]
            if len(possibilities) != 1:
                print_layout()
                print(possibilities)
                exit(0)

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        if y == side_length - 1:
            top = layout[y - 1][x]
            
            possibilities = [corner for corner in corners if corner in graph[top]]
            if len(possibilities) != 1:
                print_layout()
                print(possibilities)
                exit(0)

            corners.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            continue

        # center piece
        top = layout[y - 1][x]
        left = layout[y][x - 1]
        topleft = layout[y - 1][x - 1]
        possibilities = [node for node in nodes if node != topleft and node in graph[top] and node in graph[left]]

        if len(possibilities) != 1:
            print_layout()
            print(possibilities)
            exit(0)
        layout[y][x] = possibilities[0]
        continue

coord_1 = (47,30)
coord_2 = (29,59)
coord_3 = (56,35)

def layout_is_correct():
    one_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '1'][0]
    two_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '2'][0]
    three_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '3'][0]

    return two_pos[0] < one_pos[0] < three_pos[0] and one_pos[1] < three_pos[1] < two_pos[1]

for _ in range(3):
    if layout_is_correct():
        break
    layout = list(zip(*layout[::-1]))

if not layout_is_correct():
    layout = layout[::-1]
    for _ in range(3):
        if layout_is_correct():
            break
        layout = list(zip(*layout[::-1]))


one_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '1'][0]
two_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '2'][0]
three_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '3'][0]
twenty_twenty_six_pos = [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == '2026'][0]

side_length = (coord_1[0] - coord_2[0]) // (one_pos[0] - two_pos[0])
coord_origin = [coord_1[0] - one_pos[0] * side_length, coord_1[1] - one_pos[1] * side_length]

coord_2026 = [coord_origin[0] + twenty_twenty_six_pos[0] * side_length, coord_origin[1] + twenty_twenty_six_pos[1] * side_length]

print(coord_2026[0], coord_2026[1], sep=',')