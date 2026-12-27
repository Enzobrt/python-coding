# https://adventofcode.com/2015/day/4
import sys
from pathlib import Path
from hashlib import md5

# Añadir la raíz del proyecto a sys.path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
from readTests import get_test_list


def parte_uno(secret):
    number = 0
    limit = 100_000_000
    while True:
        hash = md5((secret + str(number)).encode()).hexdigest()
        if hash[0:5] == "00000":
            return number
        if number >= limit:
            return number
        if number % 1_000_000 == 0:
            print(number)
        number += 1


def parte_dos(secret):
    number = 0
    limit = 100_000_000
    while True:
        hash = md5((secret + str(number)).encode()).hexdigest()
        if hash[0:6] == "000000":
            print(hash)
            return number
        if number >= limit:
            return number
        if number % 1_000_000 == 0:
            print(number)
        number += 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Falta el archivo")
        exit()

    input_file = sys.argv[1]
    tests = get_test_list(input_file)

    print(parte_uno(tests))
    # print(parte_dos(tests))
