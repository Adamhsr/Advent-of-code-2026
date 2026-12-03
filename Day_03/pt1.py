with open('./Day_03/input.txt', 'r') as file:
    inp = [[(char == '#') for char in line] for line in file.read().split("\n")]

h = len(inp)
w = len(inp[0])

squares = 0

for row in range(h):
    for tree in range(w):
        if inp[row][tree]:
            for treeTwo in range(tree + 1, w):
                if not inp[row][treeTwo]:
                    continue
                
                len = treeTwo - tree

                if (row + len < h) and inp[row + len][tree] and inp[row + len][treeTwo]:
                    squares += 1


print(squares)