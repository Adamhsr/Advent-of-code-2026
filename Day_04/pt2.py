with open('./Day_04/input.txt', 'r') as file:
    inp = "".join([x for x in file.read().split("\n")])

colors = "roygbv"

def patternOfLengthNExists(barcode: str, n: int):
    if n == 0:
        return False
    
    pattern = ['?'] * n

    for i in range(len(barcode)):
        if barcode[i] == '?':
            continue
        elif pattern[i % len(pattern)] == '?':
            pattern[i % len(pattern)] = barcode[i]
        elif barcode[i] != pattern[i % len(pattern)]:
            return False

    return True

def minInstructions(barcode: str):
    for n in range(len(barcode)):
        if patternOfLengthNExists(barcode, n + 1):
            return n + 1

print(minInstructions(inp))