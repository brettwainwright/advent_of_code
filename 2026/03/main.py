from pprint import pprint



one = """
.#..#
.....
.....
.#..#
....."""

two = """
#..#
.##.
.##.
#..#"""

five = """
#.#.#
.....
#.#.#
.....
#.#.#"""

thirty = """
#####
#####
#####
#####
#####"""

one_diagonal = """
"....#..
.......
#......
.......
......#
.......
..#...."""

six_diagonal = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

one_hundred_ninety_six_diagonal = """
#######
#######
#######
#######
#######
#######
#######"""

actual = ""
with open('input.txt', 'r') as f:
    actual = f.read().rstrip('\n')

def make_matrix(mapping: str) -> list[list[int]]:

    matrix = []
    for row, i in enumerate(mapping.split('\n')):
        if i:
            d = []
            for col, j in enumerate(i):
                if j == '#':
                    d.append(1)
                elif j == '.':
                    d.append(0)
            matrix.append(d)

    pprint(matrix)
    return matrix


def find_all_trees(matrix: list[list[int]])-> list[tuple[int, int]]:

    trees: list[tuple[int, int]] = []
    
    columns: int = len(matrix[0])
    rows: int = len(matrix)
    for x in range(rows):
        for y in range(columns):
            point: int = matrix[x][y]
            if point == 1:
                trees.append((x,y))
                # print(f"Cord {x=} {y=} {point}")

    return trees


def compute_90_squares(matrix: list[list[int]], trees: list[tuple[int,int]]) -> None:

    # rows = len(matrix)
    # cols = len(matrix[0])
    squares = {}
    for idx, tree in enumerate(trees):
        x1, y1 = tree

        for other_tree in trees:
            if other_tree != tree:
                x2, y2 = other_tree

                if x1 == x2:
                    vertical_side = abs(y2 - y1)

                    x3 = x1 + vertical_side
                    y3 = y1
                    try:
                        match_one = matrix[x3][y3]
                    except Exception as e:
                        continue

                    x4 = x2 + vertical_side
                    y4 = y2
                    try:
                        match_two = matrix[x4][y4]
                    except Exception as e:
                        continue

                    if match_one + match_two == 2:
                        square_cords = tree, other_tree, (x3, y3), (x4, y4)

                        sorted_cords = tuple(sorted(square_cords))
                        squares[sorted_cords] = vertical_side

                elif y1 == y2:
                    horizontal_side = abs(x2 - x1)

                    y3 = y1 + horizontal_side
                    x3 = x1
                    try:
                        match_one = matrix[x3][y3]
                    except Exception as e:
                        continue

                    y4 = y2 + horizontal_side
                    x4 = x2
                    try:
                        match_two = matrix[x4][y4]
                    except Exception as e:
                        continue

                    if match_one + match_two == 2:
                        square_cords = tree, other_tree, (x3, y3), (x4, y4)

                        sorted_cords = tuple(sorted(square_cords))
                        squares[sorted_cords] = horizontal_side

    pprint(squares)
    print(len(squares))

    

def compute_diagonal_squares(matrix: list[list[int]], trees: list[tuple[int, int]]):

    list(zip(*matrix[::-1]))

    squares = {}
    for idx, tree in enumerate(trees):
        x1, y1 = tree

        for other_tree in trees:
            if other_tree != tree:

                x2, y2 = other_tree

                rise = abs(x2 - x1)       
                run = abs(y2 - y1)

                x3 = x1 + run
                y3 = y1 + rise

                x4 = x2 + run
                y4 = y2 + rise
                
                try:
                    match_one = matrix[x3][y3]
                except Exception as e:
                    continue

                try:
                    match_two = matrix[x4][y4]
                except Exception as e:
                    continue

                if match_one + match_two == 2:
                    square_cords = tree, other_tree, (x3, y3), (x4,y4)

                    square_cords = tree, other_tree, (x3, y3), (x4, y4)
                    sorted_cords = tuple(sorted(square_cords))
                    squares[sorted_cords] = (rise, run)

    print(squares)
    print(len(squares))



if __name__ == '__main__':
    mapping = one_hundred_ninety_six_diagonal

    matrix = make_matrix(mapping=mapping)
    trees: list[tuple[int, int]] = find_all_trees(matrix=matrix)
    # compute_90_squares(matrix=matrix,trees=trees)
    compute_diagonal_squares(matrix=matrix, trees=trees)




