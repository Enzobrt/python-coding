# https://adventofcode.com/2015/day/2
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from readTests import get_test_list


def parte_uno(instructions):
    total_box_area = 0
    for instruction in instructions:
        dimensions = [int(dimension) for dimension in instruction.split(("x"))]
        l, w, h = dimensions
        side_lw = 2*l*w
        side_wh = 2*w*h
        side_lh = 2*l*h
        box_area = side_lw + side_wh + side_lh
        extra_paper = min(side_lw, side_wh, side_lh)//2
        box_area += extra_paper

        total_box_area += box_area
    return total_box_area


def parte_dos(instructions):
    total_ribbon_length = 0
    for instruction in instructions:
        dimensions = [int(dimension) for dimension in instruction.split(("x"))]
        l, w, h = dimensions
        perimenter_lw = 2*l + 2*w
        perimenter_wh = 2*w + 2*h
        perimenter_lh = 2*l + 2*h
        ribbon_length = min(perimenter_lw, perimenter_wh, perimenter_lh)
        bow_length = l*w*h
        ribbon_length += bow_length

        total_ribbon_length += ribbon_length
    return total_ribbon_length


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Falta el archivo")
        exit()

    input_file = sys.argv[1]
    tests = get_test_list(input_file)

    print(parte_uno(tests))
    print(parte_dos(tests))
