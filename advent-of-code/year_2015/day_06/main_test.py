import pytest
from main import parte_uno, parte_dos

run_cases_1 = [
    (["turn on 0,0 through 999,999"], 1_000_000),
    (["toggle 0,0 through 999,0"], 1_000),
    (["turn off 499,499 through 500,500"], 0),
]


@pytest.mark.parametrize(
    ("input", "expected_output"), run_cases_1,
)
def test_parte_uno(input, expected_output):
    print("Parte 1")
    result = parte_uno(input)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output


run_cases_2 = [
    (["turn on 0,0 through 0,0"], 1),
    (["toggle 0,0 through 999,999"], 2_000_000)
]


@pytest.mark.parametrize(
    ("input", "expected_output"), run_cases_2,
)
def test_parte_dos(input, expected_output):
    print("Parte 2")
    result = parte_dos(input)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
