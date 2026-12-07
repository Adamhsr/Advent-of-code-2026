from re import split

with open('./Day_07/input.txt', 'r') as file:
    directions: dict[str, str] = {x.split(" is ")[0]: x.split(" is ")[1] for x in file.read().split("\n")}

def locate(marker: str) -> tuple[int, int]:
    direction: str = directions[marker]

    match split(" |,", direction):
        case ["at", x, y]:
            return (int(x), int(y))
        case [dx, dy, "from", other]:
            other_location = locate(other)
            return (other_location[0] + int(dx), other_location[1] + int(dy))
        case ["between", marker_a, "and", marker_b]:
            marker_a_location = locate(marker_a)
            marker_b_location = locate(marker_b)
            return ((marker_a_location[0] + marker_b_location[0]) // 2, (marker_a_location[1] + marker_b_location[1]) // 2)

location = locate("SHOVEL")
print(f"{location[0]},{location[1]}")