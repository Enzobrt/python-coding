import pytest
from main import parte_uno, parte_dos

run_cases_1 = [
    ("abcdef", 609043),
    ("pqrstuv", 1048970),
    ("yzbqklnj", 282749)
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
    ("abcdef", 6742839),
    ("pqrstuv", 5714438),
    ("yzbqklnj", 9962624)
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
