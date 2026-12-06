
def normal_button(x):
    return lambda y: 10 * y + x;

def mul_button(x):
    return lambda y: y * x

def div_button(x):
    return lambda y: y // x

def map_button(x1, x2):
    return lambda y: int("".join([digit if digit != str(x1) else str(x2) for digit in str(y)]))

def octal_button():
    return lambda y: int(oct(y)[2:])

def bksp_button():
    return lambda y: 0 if y < 10 else int(str(y)[0:-1])

def parse_button(text: str):
    if text == "[oct]":
        return octal_button()
    elif text == "[bksp]":
        return bksp_button()
    inner_text = text[1:-1]
    if len(inner_text) == 1:
        return normal_button(int(inner_text))
    elif inner_text[0] == '*':
        return mul_button(int(inner_text[1]))
    elif inner_text[0] == '/':
        return div_button(int(inner_text[1]))
    else:
        return map_button(int(inner_text[0]), int(inner_text[3]))

with open('./Day_05/input.txt', 'r') as file:
    buttons = [parse_button(x) for x in file.read().split(" ")]

found = set()

for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            found.add(b1(b2(b3(0))))

print(sum(found))