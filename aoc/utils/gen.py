import pathlib


TEMPLATE = """from pathlib import Path

from aoc.utils import files


def {}(input_file: Path):
    # for line in files.readline(input_file)
    return ...
"""

INIT_TEMPLATE = """from .a import solve_first
from .b import solve_second
"""


def _gen_init(path: pathlib.Path):
    path.touch()
    with open(path, "w") as f:
        f.write(INIT_TEMPLATE)


def _gen_py(path: pathlib.Path, is_a: bool):
    path.touch()
    with open(path, "w") as f:
        f.write(TEMPLATE.format("solve_first" if is_a else "solve_second"))


def gen_day(path: pathlib.Path):
    if path.exists():
        print(f"folder {path} already exists, checking for files")
    else:
        path.mkdir()
    there_is_init = False
    there_is_a, there_is_b = False, False
    there_is_example_input, there_is_first_input = False, False
    for file in path.iterdir():
        if file.name.endswith(("a.py", "b.py")):
            print(f"{file} already exists, skipping gen...")
            there_is_a |= file.name.endswith("a.py")
            there_is_b |= file.name.endswith("b.py")
            continue
        if file.name.startswith("i"):
            print(f"input {file} already exists, skipping...")
            there_is_example_input |= file.name.endswith("i0")
            there_is_first_input |= file.name.endswith("i1")
            continue
        if file.name == "__init__.py":
            print("__init__ exists, skipping...")
            there_is_init = True
            continue
    if not there_is_init:
        print("generating __init__.py...")
        _gen_init(path.joinpath("__init__.py"))
    if not there_is_a:
        print("generating a.py...")
        _gen_py(path.joinpath("a.py"), True)
    if not there_is_b:
        print("generating b.py...")
        _gen_py(path.joinpath("b.py"), False)
    if not there_is_example_input:
        print("creating i0...")
        path.joinpath("i0").touch()
    if not there_is_first_input:
        print("creating i1...")
        path.joinpath("i1").touch()
