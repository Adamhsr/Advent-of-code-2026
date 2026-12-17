from rangeset import *

with open('./Day_11/input.txt', 'r') as file:
    inp = [x.split(" ") for x in file.read().split("\n")][::-1]

# we treat ranges as left inclusive and right non inclusive
accs = RangeSet(2026, 2027)

def conditional(instruction):
    return len(instruction) == 9

def getApplied(r: RangeSet, instruction):
    if instruction[7] == ">":
        return r & (int(instruction[8]) + 1, max(r.max, int(instruction[8]) + 1))
    else:
        return r & (min(r.min, int(instruction[8])), int(instruction[8]))

def getNotApplied(r: RangeSet, instruction):
    if instruction[7] == ">":
        return r & (min(r.min, int(instruction[8]) + 1), int(instruction[8]) + 1)
    else:
        return r & (int(instruction[8]), max(r.max, int(instruction[8])))

def apply(in_set: RangeSet, a, b=1):
    '''Returns a + b*r'''
    if b == 0:
        print("Error, singulatiry detected: ", in_set, a, b)
        exit(0)
    if (b < 0):
        a += 1

    return in_set.apply(lambda in_range: (a + b * in_range[0], in_range[1] if b > 0 else -in_range[1]))

def inverseApply(instruction, r: RangeSet):
    match instruction[2:5]:
        case ["acc", "+", x] | [x, "+", "acc"]:
            # acc + x = r
            # acc = r - x
            return apply(r, -int(x))
        case ["acc", "-", x]:
            # acc - x = r
            # acc = r + x
            return apply(r, int(x))
        case [x, "-", "acc"]:
            # x - acc = r
            # acc = x - r
            return apply(r, int(x), -1)

for instruction in inp:
    if (conditional(instruction)):
        invAppl = inverseApply(instruction, accs)
        getAppl = getApplied(invAppl, instruction)
        getNoAppl = getNotApplied(accs, instruction)
        accs = getAppl | getNoAppl
    else:
        accs = inverseApply(instruction, accs)

print(accs.measure())