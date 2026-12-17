with open('./Day_11/input.txt', 'r') as file:
    inp = [x.split(" ") for x in file.read().split("\n")]

acc = 2026

def valueOf(x, acc):
    if x == "acc":
        return acc
    else:
        return int(x)

for instruction in inp:
    if len(instruction) == 9:
        if (instruction[7] == "<" and acc >= int(instruction[8])) or (instruction[7] == ">" and acc <= int(instruction[8])):
            continue
    match instruction[2:5]:
        case [a, "+", b]:
            acc = valueOf(a, acc) + valueOf(b, acc)
        case [a, "-", b]:
            acc = valueOf(a, acc) - valueOf(b, acc)

print(acc)