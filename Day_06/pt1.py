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
            

center = side_length // 2
print(layout[center][center])
