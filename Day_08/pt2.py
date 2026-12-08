from math import isqrt

with open('./Day_08/input.txt', 'r') as file:
    (seed, start, length) = [x.split(" ")[-1] for x in file.read().split("\n")]

start = int(start) + 100_000_000_000_000
length = int(length)

def find_most_recent_referance(i: int, length: int=len(seed)) -> int:
    if i < length:
        return i
    # ok, simplifying every expression into the most condensed form may have removed some redability lol
    n = (isqrt(1 + 8 * (i - length)) - 1) // 2
    return 2 * n - i + length + (n * (n + 1)) // 2

def get_char(i: int, seed: str=seed) -> str:
    # back track until we find the original character
    while i >= len(seed):
        i = find_most_recent_referance(i)
    return seed[i]

print("".join([get_char(i) for i in range(start - 1, start + length - 1)]))