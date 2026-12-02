def colorToNumber(color: chr):
    return "roygbv".index(color)

with open('./Day_02/input.txt', 'r') as file:
    inp = [colorToNumber(x) for x in file.read()]

distance: int = 0
position: int = 0

for waypoint in inp:
    if waypoint <= position:
        position -= len("roygbv")

    distance += waypoint - position
    position = waypoint

print(distance)