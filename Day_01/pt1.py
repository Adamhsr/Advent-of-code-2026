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
    result *= max(count.keys(), key=lambda x: count[x])
    count[max(count.keys(), key=lambda x: count[x])] = 0

print(result)
