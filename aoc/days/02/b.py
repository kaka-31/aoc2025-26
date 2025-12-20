import math
from pathlib import Path


def _num_consists_of_groups(num: str):
    num_len = math.floor(math.log10(abs(int(num)))) + 1
    for gr_len in range(1, num_len // 2 + 1):
        if num_len % gr_len:
            continue
        if (
            len(
                set(
                    [
                        num[i * gr_len : i * gr_len + gr_len]
                        for i in range(0, num_len // gr_len)
                    ]
                )
            )
            == 1
        ):
            return True
    return False


def count_invalid_ids_in_range(range_: str) -> int:
    l, r = map(int, range_.split("-"))
    s = 0
    for num in range(l, r + 1):
        s += num if _num_consists_of_groups(str(num)) else 0
    return s


def solve_second(input_file: Path):
    with open(input_file, "r") as f:
        content = f.read().replace("\n", "")

    ranges = content.split(",")
    ids_sum = 0
    for range_ in ranges:
        ids_sum += count_invalid_ids_in_range(range_)
    return ids_sum
