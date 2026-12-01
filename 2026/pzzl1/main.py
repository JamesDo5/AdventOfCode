from collections import defaultdict

def work():
    # BIG O of N

    # Will NOT work on inputs with fewer than 3 lines

    id2freq = defaultdict(int)
    for line in open("input.txt", "r"):
        id = int(line.strip())
        id2freq[id] += 1

    maxes = []
    for _ in range(3):
        keys = list(id2freq.keys())
        vals = list(id2freq.values())
        ind_of_max_val = vals.index(max(vals))

        maxes.append(keys[ind_of_max_val])
        
        id2freq.pop(keys[ind_of_max_val])

    return maxes[0] * maxes[1] * maxes[2]


if __name__ == "__main__":
    print(work())
