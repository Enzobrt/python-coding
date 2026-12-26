# https://adventofcode.com/2015/day/6
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from readTests import get_test_list


def parte_uno(instructions):
    grid = [[0 for _ in range(1000)] for _ in range(1000)]
    light_on = 0

    for instruction in instructions:
        instruction = instruction.split(" ")
        instruction.pop(instruction.index("through"))
        try:
            instruction.pop(instruction.index("turn"))
        except ValueError:
            pass

        if "on" in instruction:
            instruction.pop(instruction.index("on"))
            joined_instruction = ",".join(instruction)
            formated_instruction = [int(axis)
                                    for axis in joined_instruction.split((","))]

            for y in range(formated_instruction[1], formated_instruction[3] + 1):
                for x in range(formated_instruction[0], formated_instruction[2] + 1):
                    grid[y][x] = True

        if "off" in instruction:
            instruction.pop(instruction.index("off"))
            joined_instruction = ",".join(instruction)
            formated_instruction = [int(axis)
                                    for axis in joined_instruction.split((","))]

            for y in range(formated_instruction[1], formated_instruction[3] + 1):
                for x in range(formated_instruction[0], formated_instruction[2] + 1):
                    grid[y][x] = False

        if "toggle" in instruction:
            instruction.pop(instruction.index("toggle"))
            joined_instruction = ",".join(instruction)
            formated_instruction = [int(axis)
                                    for axis in joined_instruction.split((","))]

            for y in range(formated_instruction[1], formated_instruction[3] + 1):
                for x in range(formated_instruction[0], formated_instruction[2] + 1):
                    grid[y][x] = not grid[y][x]

    print(formated_instruction)

    for y in range(len(grid)):
        for x in range(len(grid)):
            if grid[y][x]:
                light_on += 1

    return light_on


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Falta el archivo")
        exit()

    input_file = sys.argv[1]
    tests = get_test_list(input_file)

    for test in tests:
        print(parte_uno(test))
