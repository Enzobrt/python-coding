# https://adventofcode.com/2015/day/2
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from readTests import get_test_list


def get_box_area(dimensions_str: str):
    dimensions = [int(dimension) for dimension in dimensions_str.split(("x"))]
    l, w, h = dimensions
    side_lw = 2*l*w
    side_wh = 2*w*h
    side_lh = 2*l*h
    box_area = side_lw + side_wh + side_lh
    extra_paper = min(side_lw, side_wh, side_lh)//2
    box_area += extra_paper
    return box_area


def get_ribbon_length(dimensions_str):
    dimensions = [int(dimension) for dimension in dimensions_str.split(("x"))]
    l, w, h = dimensions
    perimenter_lw = 2*l + 2*w
    perimenter_wh = 2*w + 2*h
    perimenter_lh = 2*l + 2*h
    ribbon_length = min(perimenter_lw, perimenter_wh, perimenter_lh)
    bow_length = l*w*h
    ribbon_length += bow_length
    return ribbon_length


if len(sys.argv) < 2:
    print("Falta el archivo")
    exit()

input_file = sys.argv[1]
tests = get_test_list(input_file)

present_sizes_list = []
total_paper_size = 0

ribbon_sizes_list = []
total_ribbon_size = 0

for test in tests:
    present_size = get_box_area(test)
    present_sizes_list.append(present_size)
    # print(present_size)
    ribbon_size = get_ribbon_length(test)
    ribbon_sizes_list.append(ribbon_size)
    # print(ribbon_size)

for square_feet in present_sizes_list:
    total_paper_size += square_feet

for length in ribbon_sizes_list:
    total_ribbon_size += length

print(f"\ntotal wrap paper size: {total_paper_size}")
print(f"total ribbon size: {total_ribbon_size}")
