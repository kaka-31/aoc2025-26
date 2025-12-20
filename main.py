import argparse
import pathlib
import importlib

from aoc.utils import gen

# usage main.py run 1
#       main.py gen 5


def _parse_args():
    parser = argparse.ArgumentParser(
        usage="main.py COMMAND DAY", description="available commands: run, gen"
    )
    parser.add_argument("cmd", type=str)
    parser.add_argument("day", type=int)
    return parser.parse_args()


def _run_solution(filepath: pathlib.Path, day_module, is_first_part: bool):
    print("first part:")
    for input_file in pathlib.Path(filepath).iterdir():
        if not (input_file.name.startswith("i") and input_file.name[1:].isnumeric()):
            continue
        answer = (
            day_module.solve_first(input_file)
            if is_first_part
            else day_module.solve_second(input_file)
        )
        print(f"input: {input_file.name}; answer: {answer}")


def main(args):
    if args.cmd == "run":
        print(f"DAY {args.day}:\n")
        for filepath in pathlib.Path("aoc/days").iterdir():
            if not (filepath.name.isnumeric() and int(filepath.name) == args.day):
                continue
            day_module = importlib.import_module(str(filepath).replace("/", "."))
            _run_solution(filepath, day_module, is_first_part=True)
            print("-" * 50 + "\nsecond part:")
            _run_solution(filepath, day_module, is_first_part=False)
            break
        else:
            print(f"day {args.day} was not found, try to gen and add code")

    if args.cmd == "gen":
        if args.day > 25 or args.day < 1:
            print("day must be int in range [1, 25]")
            return
        day_path = pathlib.Path("aoc/days").joinpath(f"{args.day:02d}")
        gen.gen_day(day_path)


if __name__ == "__main__":
    args = _parse_args()
    main(args)
