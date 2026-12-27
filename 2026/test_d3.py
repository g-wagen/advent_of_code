import pytest
from d3 import d3p1, d3p2, vector_walk

input1 = """
#...#
.....
.....
.....
#...#
"""

input2 = """
.#..#
.....
.....
.#..#
.....
"""

input3 = """
.....
.....
.##..
.##..
.....
"""

input4 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

input5 = """
#..#
.##.
.##.
#..#
"""

input6 = """
#...#
.....
..#.#
.....
#.#.#
"""

input7 = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""

input8 = """
.##..
.##.#
.....
#.##.
..##.
"""

input9 = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

input10 = """
#####
#####
#####
#####
#####
"""

input11 = """
#...#
.....
.....
.....
#...#
"""

input12 = """
.#...
....#
.....
#....
...#.
"""

input13 = """
..#..
.....
#...#
.....
..#..
"""

input14 = """
....#..
.......
#......
.......
......#
.......
..#....
"""

input15 = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""

input16 = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""

input17 = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

input18 = """
#######
#######
#######
#######
#######
#######
#######
"""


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
    assert d3p1(input) == expected


@pytest.mark.parametrize(
    argnames=("input", "expected"),
    argvalues=[
        pytest.param(input11, 1),
        pytest.param(input12, 1),
        pytest.param(input13, 1),
        pytest.param(input14, 1),
        pytest.param(input15, 6),
        pytest.param(input16, 6),
        pytest.param(input17, 5),
        pytest.param(input18, 196),
    ],
)
def test_d3p2(input, expected):
    assert d3p2(input) == expected


@pytest.mark.parametrize(
    argnames=("input", "vector", "origin", "expected"),
    argvalues=[
        pytest.param(
            input12,
            (1, 3),
            (0, 1),
            [(0, 1), (1, 4), (4, 3), (3, 0), (0, 1)],
        ),
    ],
)
def test_vector_walk(input, vector, origin, expected):
    assert vector_walk(grid=input, vector=vector, origin=origin) == expected
