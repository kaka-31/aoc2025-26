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
        pos = (pos + sign * abs_bias) % 100
        if pos == 0:
            zeros += 1
    return zeros


def solve_first(input_file: Path):
    return _count_zeros(input_file)
