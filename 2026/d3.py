from functools import lru_cache

import tqdm

data = []
with open("input.txt") as f:
    for line in f.readlines():
        data.append(list(line.strip()))

def squares_in_given_mat(given_mat):
    square_coords = []
    for curr_row in range(len(given_mat)):
        for curr_col in range(len(given_mat[0])):
            if given_mat[curr_row][curr_col] == ".":
                continue
            other_trees_in_row = [(curr_row, x) for x in range(curr_col + 1, len(given_mat[0])) if given_mat[curr_row][x] == "#"]
            if not other_trees_in_row:
                continue
            other_trees_in_col = [(x, curr_col) for x in range(curr_row + 1, len(given_mat)) if given_mat[x][curr_col] == "#"]
            if not other_trees_in_col:
                continue
            # print(curr_row, curr_col, other_trees_in_row, other_trees_in_col)
            for row_cand in other_trees_in_row:
                for col_cand in other_trees_in_col:
                    col_dist = abs(col_cand[0] - curr_row) + abs(col_cand[1] - curr_col)
                    row_dist = abs(row_cand[0] - curr_row) + abs(row_cand[1] - curr_col)
                    if col_dist != row_dist:
                        continue
                    if given_mat[curr_row + col_dist][curr_col + col_dist] == "#":
                        square_coords.append(
                            [(curr_row, curr_col), (curr_row, curr_col + col_dist), (curr_row + row_dist, curr_col),
                             (curr_row + col_dist, curr_col + col_dist)])
    return len(square_coords)

print("Part1: ", squares_in_given_mat(data))

trees = set()
for i in range(0, len(data)):
    for j in range(len(data[0])):
        if data[i][j] == "#":
         trees.add((i, j))

part2_trees = []
part_2_squares = set()

for i in trees:
    for j in trees:
        if i == j:
            continue
        dr, dc = j[0] - i[0], j[1]- i[1]
        for rr, rc in ((-dc, dr), (dc, -dr)):
            c = (i[0] + rr, i[1] + rc)
            d = (j[0] + rr, j[1] + rc)
            if c in trees and d in trees:
                part_2_squares.add(frozenset((i,j,c,d)))
print("Part2: ", len(part_2_squares))