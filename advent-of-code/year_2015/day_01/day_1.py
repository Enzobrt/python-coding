# https://adventofcode.com/2015/day/1
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from readTests import get_test_list


def get_floor_number_part1(instructions: str):
    floor = 0
    for character in instructions:
        if character == "(":
            floor += 1
        elif character == ")":
            floor -= 1
    return floor


def get_floor_number_part2(instructions: str):
    floor = 0
    index = 0
    for character in instructions:
        index += 1
        if character == "(":
            floor += 1
        if character == ")":
            floor -= 1
        # print(f"floor: {floor}, index: {index}")
        if floor == -1:
            return index
    return floor


if len(sys.argv) < 2:
    print("Falta el archivo")
    exit()

input_file = sys.argv[1]
tests = get_test_list(input_file)

for test in tests:
    # print(test)
    # print(get_floor_number_part1(test))
    print(get_floor_number_part2(test))
