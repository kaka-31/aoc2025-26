from pathlib import Path
import typing as tp


def readline(file: Path) -> tp.Generator[tp.Any, tp.Any, str]:
    with open(file, "r") as f:
        while line := f.readline():
            yield line.strip()
