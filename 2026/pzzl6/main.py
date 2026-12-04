from collections import defaultdict

def findAllSqDwnRght(i, j, len_i, len_j, tr_mp):
    # Assume all the squares from indices earlier have already been covered

    my_squares = 0
    for sq_sidelen in range(1,min(len_i-i,len_j-j)):
        for sq_rot in range(0,sq_sidelen):
            if tr_mp[i][j+sq_rot]=='#' and tr_mp[i+sq_rot][j+sq_sidelen]=='#' and tr_mp[i+sq_sidelen][j+sq_sidelen-sq_rot]=='#' and tr_mp[i+sq_sidelen-sq_rot][j]=='#':
                my_squares +=1
                # print(i,j, "sq: toplef", i,j+sq_rot, "toprig", i+sq_rot,j+sq_sidelen, "botrig", i+sq_sidelen,j+sq_sidelen-sq_rot, "botlef", i+sq_sidelen-sq_rot,j)

    return my_squares


def squares(tree_map):

    map_hei = len(tree_map)
    map_wid = len(tree_map[0])

    total_sq = 0
    for row in range(map_hei):
        for col in range(map_wid):
            total_sq += findAllSqDwnRght(row, col, map_hei, map_wid, tree_map)

    return total_sq

def do_tests():
    first_1 ="""#...#
.....
.....
.....
#...#"""
    second_1 =""".#...
....#
.....
#....
...#."""
    third_1 ="""..#..
.....
#...#
.....
..#.."""
    fourth_1 ="""....#..
.......
#......
.......
......#
.......
..#...."""
    first_6 ="""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
    second_6 ="""..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
    first_5 ="""#.###
.##.#
##.##
.#.#.
.##.#"""
    first_196 ="""#######
#######
#######
#######
#######
#######
#######"""
    print(squares(first_1.split()),"1")
    print(squares(second_1.split()),"1")
    print(squares(third_1.split()),"1")
    print(squares(fourth_1.split()),"1")
    print(squares(first_6.split()),"6")
    print(squares(second_6.split()),"6")
    print(squares(first_5.split()),"5")
    print(squares(first_196.split()),"196")

if __name__ == "__main__":

    do_tests()

    input_tree_map = []
    with open('input.txt', 'r') as file:
        for line in file:
            input_tree_map.append(line.strip())
    print(squares(input_tree_map))
