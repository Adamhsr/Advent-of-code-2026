with open('./Day_04/input.txt', 'r') as file:
    inp = [x for x in file.read().split("\n")]

colors = "roygbv"

def validPattern(barcode: str, pattern: str):
    if len(pattern) == 0:
        return False
    if len(barcode) == 0:
        return True
    
    for i in range(len(barcode)):
        if barcode[i] == '?':
            continue
        elif barcode[i] != pattern[i % len(pattern)]:
            return False

    return True

def minInstructions(barcode: str, pattern: str = ""):
    position = len(pattern)

    if validPattern(barcode, pattern):
        return len(pattern)

    if barcode[position] in colors:
        return minInstructions(barcode, pattern + barcode[position])
    else:
        return min([minInstructions(barcode, pattern + color) for color in colors])

print(sum([minInstructions(barcode) for barcode in inp]))