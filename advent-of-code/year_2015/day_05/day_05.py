# https://adventofcode.com/2015/day/5
import sys
from pathlib import Path

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from readTests import get_test_list


def is_nice_part1(string):
    vowels = "aeiou"
    vowel_count = 0
    has_duplicate = False
    naughty_patterns = ["ab", "cd", "pq", "xy"]
    for index, letter in enumerate(string):
        if letter in vowels:
            vowel_count += 1
        if index == 0:
            continue
        if string[index - 1] == letter:
            has_duplicate = True
        if string[index - 1] + letter in naughty_patterns:
            return False

    if vowel_count >= 3 and has_duplicate:
        return True
    return False


def is_nice_part2(string):
    has_pair = False
    has_duplicate = False
    duplicates = {}
    for index, letter in enumerate(string):
        if index == 0:
            continue

        pair = string[index - 1] + letter

        if pair in duplicates.keys() and index - 1 - duplicates[pair][0] >= 2:
            duplicates[pair][1] += 1
        else:
            duplicates[pair] = [index - 1, 1]

        if index + 1 < len(string) and string[index - 1] == string[index + 1]:
            has_pair = True

    for duplicate in duplicates:
        if string.count(duplicate) >= 2:
            print(duplicate, string.count(duplicate))
            has_duplicate = True

    return has_pair and has_duplicate


if len(sys.argv) < 2:
    print("Falta el archivo")
    exit()

input_file = sys.argv[1]
tests = get_test_list(input_file)

nice_strings = []

for test in tests:
    # analized_string = is_nice_part1(test)
    # if analized_string:
    #     nice_strings.append(test)

    analized_string = is_nice_part2(test)
    if analized_string:
        nice_strings.append(test)

print(f"nice strings: {len(nice_strings)}")
