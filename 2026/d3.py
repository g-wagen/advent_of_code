from pathlib import Path


def get_starts(grid: list[str]) -> list[tuple[int, int]]:
    starts = []
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if col == "#":
                starts.append((r, c))
    return starts


def find_squares(grid: list[str], start_row: int, start_col: int) -> set[tuple]:
    current_row = start_row
    current_col = start_col

    squares = set()

    while True:
        try:
            new_row = current_row + 1
            new_col = current_col + 1

            tleft = (start_row, start_col)
            tright = (start_row, new_col)
            bleft = (new_row, start_col)
            bright = (new_row, new_col)

            coordinates = (tleft, tright, bleft, bright)

            corners = []

            for c in coordinates:
                row = c[0]
                col = c[1]
                corners.append(grid[row][col])

            if corners == 4 * ["#"]:
                squares.add(coordinates)

            current_row += 1
            current_col += 1

        except IndexError:
            break

    return squares


def d3p1(input: str) -> int:
    output = 0
    lines = input.splitlines()

    array = []

    for line in lines:
        temp = [x for x in line]
        array.append(temp)

    for s in get_starts(array):
        squares = find_squares(array, s[0], s[1])
        output += len(squares)

    return output


def v_rot_90_cw(v: tuple[int, int]) -> tuple[int, int]:
    """
    Rotate vector by 90 degrees clockwise:

    v(x,y) -> v(y,-x)
    """
    return (v[1], -v[0])


def vector_walk(grid: list[str], vector: tuple[int, int], origin: tuple[int, int]):
    corner_coords = [origin]

    start = origin
    v = vector
    new_v = (start[0] + v[0], start[1] + v[1])
    corner_coords.append(new_v)

    for i in range(3):
        try:
            start = new_v
            v = v_rot_90_cw(v)
            new_v = (start[0] + v[0], start[1] + v[1])
            corner_coords.append(new_v)
        except IndexError:
            pass

    return corner_coords


def is_square(grid: list[str], coords: list[tuple]) -> bool:
    out = []
    try:
        for c in coords:
            out.append(grid[c[0]][c[1]])
        return all(x == "#" for x in out) and len(coords) == 5 and coords[0] == coords[-1:]
    except IndexError:
        return False


def d3p2(input: str) -> int:
    output = 0
    lines = input.splitlines()

    array = []

    for line in lines:
        temp = [x for x in line]
        array.append(temp)

    starts = get_starts(array)
    squares = set()

    for coord in starts:
        v = None
        for coord2 in starts:
            if coord == coord2:
                continue
            if not v:
                v = (abs(coord2[0] - coord[0]), abs(coord2[1] - coord[1]))

            possible_square = vector_walk(grid=array, vector=v, origin=coord)

            if is_square(grid=array, coords=possible_square):
                squares.add(possible_square)

    return len(squares)


if __name__ == "__main__":
    puzzle_input = Path("d3i.txt").read_text()
    result_d3p1 = d3p1(puzzle_input)
    print("d3p1:", result_d3p1)

    result_d3p2 = d3p2(puzzle_input)
    print("d3p2:", result_d3p2)
