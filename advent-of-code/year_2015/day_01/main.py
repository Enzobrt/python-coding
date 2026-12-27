# https://adventofcode.com/2015/day/1
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from readTests import get_test_list


def parte_uno(instructions: str):
    floor = 0
    for instruction in instructions:
        for character in instruction:
            if character == "(":
                floor += 1
            elif character == ")":
                floor -= 1
    return floor


def parte_dos(instructions: str):
    floor = 0
    index = 0
    for instruction in instructions:
        for character in instruction:
            index += 1
            if character == "(":
                floor += 1
            if character == ")":
                floor -= 1
            if floor == -1:
                return index
    return floor


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Falta el archivo")
        exit()

    input_file = sys.argv[1]
    tests = get_test_list(input_file)

    for test in tests:
        # print(parte_uno(tests))
        print(parte_dos(tests))
