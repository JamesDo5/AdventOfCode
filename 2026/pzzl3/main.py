from collections import defaultdict

def work():
    order = "roygbv"

    with open('input.txt') as f:
        prgrm = f.readline().strip()

    prev = 'r'
    total_dist = 0
    for waypt in prgrm:
        if order.index(waypt) > order.index(prev):
            total_dist += order.index(waypt) - order.index(prev)
        else: 
            total_dist += ( 6-order.index(prev) ) + order.index(waypt)
        prev = waypt

    return total_dist


if __name__ == "__main__":
    print(work())
