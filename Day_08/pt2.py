with open('./Day_08/input.txt', 'r') as file:
    (seed, start, length) = [x.split(" ")[-1] for x in file.read().split("\n")]

start = int(start) + 100000000000000
length = int(length)

generated = seed
n = 1

def find_most_recent_referance(i, seed=seed):
    if i < len(seed):
        return i
    # simulate length growth
    cur_len = len(seed)
    n = 1
    while cur_len + n < i + 1:
        cur_len += n
        n += 1

    writing_from = 2 * (n - 1)
    while cur_len + 1 < i + 1:
        cur_len += 1
        writing_from -= 1

    return writing_from

def get_char(i: int, seed: str=seed) -> str:
    if i < len(seed):
        return seed[i]
    
    result = get_char(find_most_recent_referance(i))

    return result

answer: str = ""

for i in range(start - 1, start + length - 1):
    print(".", end="", flush=True)
    answer += get_char(i)

print()
print(answer)