def colorToNumber(color: chr):
    return "roygbv".index(color)

with open('./Day_02/input.txt', 'r') as file:
    inp = sorted([colorToNumber(x) for x in file.read()], key= lambda x: -x if x != 0 else -6)

distance: int = 0
position: int = 0

for waypoint in inp:
    if waypoint <= position:
        position -= len("roygbv")

    distance += waypoint - position
    position = waypoint

print(distance)