from collections import defaultdict

def work(l):
    order = "roygbv"

    prev = 'r'
    total_dist = 0
    for waypt in l:
        total_dist += order.index(waypt) - order.index(prev)

        total_dist += 6 if order.index(waypt) <= order.index(prev) else 0

        prev = waypt

    return total_dist


def rearrange():
    values = "oygbvr"

    with open('input.txt') as f:
        prgrm = f.readline().strip()

    wypt2freq = defaultdict(int)
    for waypt in prgrm:
        wypt2freq[waypt] += 1

    rearranged = []
    for v in values[::-1]:
        for _ in range(wypt2freq[v]):
            rearranged.append(v)

    return rearranged


if __name__ == "__main__":
    # print(rearrange())
    print(work(rearrange()))
