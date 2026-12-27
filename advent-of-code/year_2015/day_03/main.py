# https://adventofcode.com/2015/day/3
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from readTests import get_test_list


def parte_uno(instrucions):
    houses = {(0, 0)}
    current_x = 0
    current_y = 0
    for instrucion in instrucions:
        print(instrucion)
        for direction in instrucion:
            if direction == "^":
                current_y += 1
            if direction == "v":
                current_y -= 1
            if direction == "<":
                current_x -= 1
            if direction == ">":
                current_x += 1
            houses.add((current_x, current_y))
    return len(houses)


def parte_dos(instrucions):
    houses = {(0, 0)}
    santa_x = 0
    santa_y = 0
    robosanta_x = 0
    robosanta_y = 0
    for instrucion in instrucions:
        for index, direction in enumerate(instrucion):
            if index % 2 == 0:
                match direction:
                    case "^":
                        santa_y += 1
                    case "v":
                        santa_y -= 1
                    case "<":
                        santa_x -= 1
                    case ">":
                        santa_x += 1
                houses.add((santa_x, santa_y))
            else:
                match direction:
                    case "^":
                        robosanta_y += 1
                    case "v":
                        robosanta_y -= 1
                    case "<":
                        robosanta_x -= 1
                    case ">":
                        robosanta_x += 1
                houses.add((robosanta_x, robosanta_y))
    return len(houses)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Falta el archivo")
        exit()

    input_file = sys.argv[1]
    tests = get_test_list(input_file)

    print(parte_uno(tests))
    print(parte_dos(tests))
