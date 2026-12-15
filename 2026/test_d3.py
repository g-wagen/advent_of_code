import pytest
from d3 import run_d3p1

input1 = """#...#
.....
.....
.....
#...#"""

input2 = """.#..#
.....
.....
.#..#
....."""

input3 = """.....
.....
.##..
.##..
....."""

input4 = """#.###
.##.#
##.##
.#.#.
.##.#"""

input5 = """#..#
.##.
.##.
#..#"""

input6 = """#...#
.....
..#.#
.....
#.#.#"""

input7 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""

input8 = """.##..
.##.#
.....
#.##.
..##."""

input9 = """#.#.#
.....
#.#.#
.....
#.#.#"""

input10 = """#####
#####
#####
#####
#####"""


@pytest.mark.parametrize(
    argnames=("input", "expected"),
    argvalues=[
        pytest.param(input1, 1),
        pytest.param(input2, 1),
        pytest.param(input3, 1),
        pytest.param(input4, 1),
        pytest.param(input5, 2),
        pytest.param(input6, 2),
        pytest.param(input7, 2),
        pytest.param(input8, 2),
        pytest.param(input9, 5),
        pytest.param(input10, 30),
    ],
)
def test_d3p1(input, expected):
    assert run_d3p1(input) == expected
