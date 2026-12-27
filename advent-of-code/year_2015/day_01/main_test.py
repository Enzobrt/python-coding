import pytest
from main import parte_uno, parte_dos

run_cases_1 = [
    ("(())", 0),
    ("()()", 0),
    ("(((", 3),
    ("(()(()(", 3),
    ("))(((((", 3),
    ("())", -1),
    ("))(", -1),
    (")))", -3),
    (")())())", -3)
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
    (")", 1),
    ("()())", 5)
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
