from collections import defaultdict

def findAllSqDwnRght(i, j, len_i, len_j, tr_mp):
    # Assume all the squares from indices earlier have already been covered
    # Assume I am '#'

    my_squares = 0
    for sq_size in range(1,min(len_i-i,len_j-j)):
        if tr_mp[i+sq_size][j+sq_size] == '#' and tr_mp[i+sq_size][j] == '#' and tr_mp[i][j+sq_size] == '#':
            my_squares +=1

    return my_squares


def squares():

    tree_map = []
    with open('input.txt', 'r') as file:
        for line in file:
            tree_map.append(line.strip())

    map_hei = len(tree_map)
    map_wid = len(tree_map[0])

    total_sq = 0
    for row in range(map_hei):
        for col in range(map_wid):
            if tree_map[row][col] == '#':
                total_sq += findAllSqDwnRght(row, col, map_hei, map_wid, tree_map)

    return total_sq


if __name__ == "__main__":
    print(squares())
