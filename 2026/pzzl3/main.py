from collections import defaultdict

def work():
    order = "roygbv"

    prgrm = open("input.txt", "r")

    prev = 'r'
    total_dist = 0
    for waypt in prgrm:
        if order.index(waypt) > order.index(waypt):
            total_dist += order.index(waypt) - order.index(waypt)
        else: 
            total_dist += ( 6-order.index(prev) ) + order.index(waypt)

    return total_dist


if __name__ == "__main__":
    print(work())
