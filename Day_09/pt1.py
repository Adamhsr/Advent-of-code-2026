with open('./Day_09/input.txt', 'r') as file:
    inp = [list(x) for x in file.read().split("\n")]

def pp(board):
    # print("╔" + "═" * len(board[0]) + "╗")
    for row in board:
        # print("║", end="")
        for char in row:
            print(char, end="")
        # print("║")
        print()
    # print("╚" + "═" * len(board[0]) + "╝")

def getPiece(x, y, board=inp):
    if x < 0 or y < 0 or x >= len(board[0]) or y >= len(board):
        return "#"
    return board[y][x]

def getConnections(x, y, board=inp):
    connections = [0, 0, 0, 0]
    # up
    connections[0] = 1 * (getPiece(x, y - 1, board) in "F7|")
    # right
    connections[1] = 1 * (getPiece(x + 1, y, board) in "7J-")
    # down
    connections[2] = 1 * (getPiece(x, y + 1, board) in "JL|")
    # left
    connections[3] = 1 * (getPiece(x - 1, y, board) in "LF-")
    if sum(connections) < 2:
        # up
        connections[0] += 1 * (getPiece(x, y - 1, board) == ".")
        # right
        connections[1] += 1 * (getPiece(x + 1, y, board) == ".")
        # down
        connections[2] += 1 * (getPiece(x, y + 1, board) == ".")
        # left
        connections[3] += 1 * (getPiece(x - 1, y, board) == ".")

    return connections

def getConnector(connections):
    match connections:
        case [1, 1, 0, 0]:
            return "L"
        case [1, 0, 1, 0]:
            return "|"
        case [1, 0, 0, 1]:
            return "J"
        case [0, 1, 1, 0]:
            return "F"
        case [0, 1, 0, 1]:
            return "-"
        case [0, 0, 1, 1]:
            return "7"

def deducePiece(x, y, board=inp):
    connections = getConnections(x, y, board)
    if sum(connections) == 2:
        board[y][x] = getConnector(connections)
        return True
    return False

def tileCost(x, y, tile):
    factor = 1 + y + 1000 * x
    match tile:
        case "|":
            return 2 * factor
        case "-":
            return 3 * factor
        case "F":
            return 5 * factor
        case "7":
            return 7 * factor
        case "L":
            return 11 * factor
        case "J":
            return 13 * factor
    return 0

def boardCost(board=inp):
    cost = 0
    for y in range(len(board)):
        for x in range(len(board[0])):
            cost += tileCost(x, y, board[y][x])
    return cost

checking = [(x, y) for y in range(len(inp)) for x in range(len(inp[0])) if inp[y][x] == "."]

deduced = 1;
while deduced != 0:
    deduced = 0
    new_checking = []
    for pos in checking:
        if deducePiece(pos[0], pos[1]):
            deduced += 1
        else:
            new_checking += [pos]
    checking = new_checking

# pp(inp)
print(boardCost())