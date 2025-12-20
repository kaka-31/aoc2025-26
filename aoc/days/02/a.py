import math
from pathlib import Path


def count_invalid_ids_in_range(range_: str) -> int:
    l, r = map(int, range_.split("-"))
    s = 0
    for num in range(l, r + 1):
        num_len = math.floor(math.log10(abs(num))) + 1
        if num_len % 2:
            continue
        s += num if str(num)[: num_len // 2] == str(num)[num_len // 2 :] else 0
    return s


def solve_first(input_file: Path):
    with open(input_file, "r") as f:
        content = f.read().replace("\n", "")

    ranges = content.split(",")
    ids_sum = 0
    for range_ in ranges:
        ids_sum += count_invalid_ids_in_range(range_)
    return ids_sum
