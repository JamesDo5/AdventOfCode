from collections import defaultdict

def findAllSqDwnRght(i, j, len_i, len_j, blprnt, vstd):
    # RECURSIVE
    # Assume all the squares from indices earlier have already been covered
    # Assume I am '#'

    # BASE CASE I'm an edge or I've been vstd
    if i+1 >= len_i or j+1 >=len_j:
    # if vstd[i,j] == True or i+1 >= len_i or j+1 >=len_j:
        return 0

    my_squares = 0
    for sq_size in range(1,min(len_i-i,len_j-j))
        if blprnt[i+sq_size][j+sq_size]

    more_tr_squares = 

    vstd[i,j] = True

    # Base case I'm next to a border, I have just one possible square


def squares():
    # Idea: DFS, when we see a hash we check all its possible squares,
    # then DFS on all those indices with hashes and check their squares

    tree_map = []
    with open('input.txt', 'r') as file:
        for line in file:
            tree_map.append[line.strip()]

    map_hei = len(tree_map)
    map_wid = len(tree_map[0])
    # LARGEST_SQ = min(map_hei,map_wid)

    visited = [[False for _ in map_wid] for map_hei in tree_map]

    total_sq = 0
    for row in range(map_hei):
        for col in range(map_wid):
            if tree_map[row][col] == '#' and not visited[row][col]:
                total_sq += findAllSqDwnRght(row, col, visited, map_hei, map_wid)

    return total_sq


if __name__ == "__main__":
    print(squares())
