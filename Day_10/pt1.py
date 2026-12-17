with open('./Day_10/input.txt', 'r') as file:
    mazes = [[list(row) for row in x.split("\n")] for x in file.read().split("\n\n")]

def getRobots(maze):
    robots = []
    for y in range(len(maze)):
        for x in range(len(maze[0])):
            if maze[y][x] == "@":
                robots += [(x, y)]
    return robots

def getChar(maze, pos):
    return maze[pos[1]][pos[0]]

def getNeighbours(pos):
    return [
        (pos[0] + 1, pos[1]),
        (pos[0] - 1, pos[1]),
        (pos[0], pos[1] + 1),
        (pos[0], pos[1] - 1)
    ]

def solveRobot(maze, robot, visited=set()):
    minDistance = -1
    for npos in getNeighbours(robot):
        if npos in visited:
            continue
        match getChar(maze, npos):
            case "S":
                minDistance = 1
                break
            case "#":
                continue
            case ".":
                potentialDistance = 1 + solveRobot(maze, npos, visited.union(set([robot])))
                if potentialDistance != 0 and (minDistance == -1 or potentialDistance < minDistance):
                    minDistance = potentialDistance
    return minDistance

prod = 1

for maze in mazes:
    instructions = 0
    for robot in getRobots(maze):
        instructions += solveRobot(maze, robot)
    prod *= instructions

print(prod)