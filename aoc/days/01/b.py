from pathlib import Path

from aoc.utils import files


def _parse_line(line: str) -> tuple[int, int]:
    orientation = -1 if line[0] == "L" else 1
    return orientation, int(line[1:])


def _count_zeros(file: Path) -> int:
    zeros = 0
    pos = 50
    for line in files.readline(file):
        sign, abs_bias = _parse_line(line)
        full_circles = abs_bias // 100
        mod_bias = abs_bias % 100
        zero_passed = (
            (pos + sign * mod_bias <= 0) or (pos + sign * mod_bias >= 100)
        ) * (pos != 0)
        zeros += full_circles + zero_passed
        pos = (pos + sign * abs_bias) % 100
    return zeros


def solve_second(input_file: Path):
    return _count_zeros(input_file)
