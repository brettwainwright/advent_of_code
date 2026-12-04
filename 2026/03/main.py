
from pprint import pprint

ex_one = """
#.#.#
.....
#.#.#
.....
#.#.#"""

ex_two = """
#..#
.##.
.##.
#..#"""

def make_matrix(mapping: str) -> list[list]:

    print(mapping)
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

matrix: list[list] = make_matrix(mapping=ex_one)

def find_all_trees(matrix: list[list])-> tuple[tuple[int, int]]:

    trees: list[tuple[int, int]] = []
    
    columns: int = len(matrix[0])
    rows: int = len(matrix)
    for x in range(rows):
        for y in range(columns):
            point: int = matrix[x][y]
            if point == 1:
                trees.append((x,y))
                print(f"Cord {x=} {y=} {point}")

    found_trees: tuple[tuple[int, int], ...] = tuple(trees)

    pprint(object=found_trees)
    return found_trees

trees: tuple[tuple[int,int]] = find_all_trees(matrix=matrix)

squares = 0 
for idx1, tree in enumerate(trees):
    print(f"tree {idx1} {tree}")
    x1, y1 = tree

    for idx2, other_tree in enumerate(trees):
        if other_tree != tree:
            x2, y2 = other_tree

            if x1 == x2 and y2 > y1:
                side: int = y2 - y1

                bottom_left: tuple[int, int] = (x1 + side, y1)
                bottom_right: tuple[int, int] = (x1 + side, y2)

                print(f"top edge {tree} -> {other_tree} {side=} check {bottom_left} and {bottom_right}")

                bottom_row: int = x1 + side

                if bottom_row >= len(matrix):
                    continue

                if matrix[bottom_row][y1] == 1 and matrix[bottom_row][y2] == 1:
                    squares += 1

print(f"{squares=}")

    

# print(manhattan_distance(1,4,2,0))
        

# t = dist(data)
# print(t)

## Every Row - Every Column

    

# print(data)

## need to find the difference between x and y and see if the difference is the same that make it a square

## give a unique id to each point in the grid
## find the difference between each # for a column
## find the difference between each # for a row

        # 1      1
    ### 1, 2, 3, 4, 5,
#     1 #  .  #  .  # 
#  1  2 .  .  #  .  .
#     3 #  .  #  .  #
#  1  4 .  .  #  .  .
#     5 #  .  #  .  #
