import pytest
from main import parte_uno, parte_dos

run_cases_1 = [
    (["123 -> a"], 123),
    (["123 -> x",
      "456 -> y",
      "x AND y -> d",
      "x OR y -> e",
      "x LSHIFT 2 -> f",
      "y RSHIFT 2 -> g",
      "NOT x -> h",
      "NOT y -> i",
      "d AND e -> j",
      "f OR g -> k",
      "h AND i -> l",
      "j OR k -> m",
      "m OR l -> a",
      ],
     65534)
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


# run_cases_2 = [
#     ("hello", None)
# ]
#
#
# @pytest.mark.parametrize(
#     ("input", "expected_output"), run_cases_2,
# )
# def test_parte_dos(input, expected_output):
#     print("\nParte 2\n")
#     result = parte_dos(input)
#     print(f"Expected: {expected_output}")
#     print(f"Actual:   {result}")
#     assert result == expected_output
