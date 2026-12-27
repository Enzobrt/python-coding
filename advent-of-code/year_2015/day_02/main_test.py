import pytest
from main import parte_uno, parte_dos

run_cases_1 = [
    (["2x3x4"], 58),
    (["1x1x10"], 43)
]


@pytest.mark.parametrize(
    ("input", "expected_output"), run_cases_1,
)
def test_parte_uno(input, expected_output):
    print("\nParte 1\n")
    result = parte_uno(input)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output


run_cases_2 = [
    (["2x3x4"], 34),
    (["1x1x10"], 14)
]


@pytest.mark.parametrize(
    ("input", "expected_output"), run_cases_2,
)
def test_parte_dos(input, expected_output):
    print("\nParte 2\n")
    result = parte_dos(input)
    print(f"Expected: {expected_output}")
    print(f"Actual:   {result}")
    assert result == expected_output
