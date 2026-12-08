with open('./Day_08/input.txt', 'r') as file:
    (seed, start, length) = [x.split(" ")[-1] for x in file.read().split("\n")]

start = int(start)
length = int(length)

generated = seed
n = 1

while len(generated) < start + length:
    # extend seed
    for i in range(2 * n - 1, n - 1, -1):
        generated += generated[i - 1]
    n += 1

print(generated[start - 1:start + length - 1])