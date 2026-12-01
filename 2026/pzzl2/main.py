from collections import defaultdict

def work():
    # BIG O of N

    # Will NOT work on inputs with fewer than 3 lines

    id2freq = defaultdict(int)
    for line in open("../pzzl1/input.txt", "r"):
        id = int(line.strip())
        id2freq[id] += 1

    mins = []
    for _ in range(3):
        keys = list(id2freq.keys())
        vals = list(id2freq.values())
        ind_of_min_val = vals.index(min(vals))

        mins.append(keys[ind_of_min_val])
        
        id2freq.pop(keys[ind_of_min_val])

    return mins[0] * mins[1] * mins[2]


if __name__ == "__main__":
    print(work())
