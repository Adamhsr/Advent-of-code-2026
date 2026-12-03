
with open('./Day_03/input.txt', 'r') as file:
    inp = [[(char == '#') for char in line] for line in file.read().split("\n")]

h = len(inp)
w = len(inp[0])

def cornersOfSquare(treeOneX, treeOneY, treeTwoX, treeTwoY):
    delX = treeTwoX - treeOneX
    delY = treeTwoY - treeOneY

    treeThreeX = treeOneY - delY
    treeThreeY = treeOneX + delX

    treeFourX = treeTwoY - delY
    treeFourY = treeTwoX + delX


    if treeThreeY >= h or treeFourY >= h or treeThreeX < 0 or treeFourX < 0:
        return False

    return inp[treeThreeY][treeThreeX] and inp[treeFourY][treeFourX]

squares = 0

for treeOneY in range(h):
    for treeOneX in range(w):
        if not inp[treeOneY][treeOneX]:
            continue

        for treeTwoY in range(treeOneY, h):
            for treeTwoX in range(treeOneX + 1, w):
                if not inp[treeTwoY][treeTwoX]:
                    continue

                if cornersOfSquare(treeOneX, treeOneY, treeTwoX, treeTwoY):
                    squares += 1


print(squares)