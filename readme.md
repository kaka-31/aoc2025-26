# Codegen for Advent Of Code.

Generate boilerplate files to run solutions for part 1 and 2.

### Gen
Run `python main.py gen 1` to generate files for day **1** and start coding your solution **without** creating files and folders **manually**. Files `a.py`, `b.py`, `i0` and `i1` are generated in `aoc/days/{day_number}` directory. `a.py` must have `solve_first` function and `b.py` should have `solve_second` function. These functions must return an answer for the puzzle. They recieve puzzle input file as filepath.Path. If you run `gen` command then these functions **are already created**. The only thing left is to write the puzzle solution.

```python
# this is a generated content of a.py file
from pathlib import Path

from aoc.utils import files


def solve_first(input_file: Path):
    # for line in files.readline(input_file)
    return ...
```

### Run
Paste example and main puzzle input into `i0` and `i1` files correspondingly. Then run `python main.py run 1` to run solutions for day **1**:

```
$ python3.12 main.py run 1
DAY 1:

first part:
input: i0; answer: 3
input: i1; answer: 1071
--------------------------------------------------
second part:
first part:
input: i0; answer: 6
input: i1; answer: 6700
```
