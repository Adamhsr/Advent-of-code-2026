with open('./Day_01/input.txt', 'r') as file:
    inp = [int(x) for x in file.read().split("\n")]

count: dict[int, int] = {}

for num in inp:
    if num not in count:
        count[num] = 1
    else:
        count[num] += 1

result: int = 1

for i in range(3):
    result *= min(count.keys(), key=lambda x: count[x])
    count.pop(min(count.keys(), key=lambda x: count[x]))

print(result)
