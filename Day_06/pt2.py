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

# fill out grid
for y in range(side_length):
    for x in range(side_length):
        # top left corner (just pick one)
        if x == y == 0:
            layout[0][0] = corners.pop()
            
        # top right corner
        elif y == 0 and x == side_length - 1:
            left = layout[y][x-1]
            possibilities = [corner for corner in corners if corner in graph[left]]

            corners.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            
        # top or bottom edge
        elif (y == 0 or y == side_length - 1) and 0 < x < side_length - 1:
            left = layout[y][x-1]
            possibilities = [edge for edge in edges if edge in graph[left]]

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            
        # left or right edge
        elif (x == 0 or x == side_length - 1) and 0 < y < side_length - 1:
            top = layout[y - 1][x]
            
            possibilities = [edge for edge in edges if edge in graph[top]]

            edges.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            
        # bottom corners
        elif y == side_length - 1:
            top = layout[y - 1][x]
            
            possibilities = [corner for corner in corners if corner in graph[top]]

            corners.remove(possibilities[0])
            layout[y][x] = possibilities[0]
            
        # center piece
        else:
            top = layout[y - 1][x]
            left = layout[y][x - 1]
            topleft = layout[y - 1][x - 1]
            possibilities = [node for node in nodes if node != topleft and node in graph[top] and node in graph[left]]

            layout[y][x] = possibilities[0]

# DEFNITIONS:
# x_pos   := position of light #x in the layout array
# coord_x := the coordinates of light #x in the real world   

def get_pos(light):
    return [(x, y) for x in range(side_length) for y in range(side_length) if layout[y][x] == light][0]

coord_1 = (47,30)
coord_2 = (29,59)
coord_3 = (56,35)

def layout_is_correct():
    one_pos = get_pos('1')
    two_pos = get_pos('2')
    three_pos = get_pos('3')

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


one_pos = get_pos('1')
two_pos = get_pos('2')
twenty_twenty_six_pos = get_pos('2026')

wire_length = (coord_1[0] - coord_2[0]) // (one_pos[0] - two_pos[0])

coord_2026 = (coord_1[0] - one_pos[0] * wire_length + twenty_twenty_six_pos[0],
              coord_1[1] - one_pos[1] * wire_length + twenty_twenty_six_pos[1])

print(coord_2026[0], coord_2026[1], sep=',')