from collections import defaultdict
import math

def password():
    node2conns = defaultdict(set)
    with open("input.txt", 'r') as file:
        seed = file.readline().strip()[6:]
        pw_start = int(file.readline().strip()[15:])
        pw_len = int(file.readline().strip()[17:])

    steps = int(0.5* (math.sqrt((8 * (pw_start+pw_len)) + 1) - 1))
    print("steps",steps)
    pw = str(seed)
    i = 0
    while len(pw) < (steps*2)-1:
        pw = pw + pw[i:i+i+1][::-1]
        i += 1

    final_extension = pw[steps-1:steps+steps-1][::-1]
    print("pw",len(pw))
    print("final_extension",len(final_extension))

    return final_extension[pw_start-1:pw_start+pw_len-1]
        
if __name__ == "__main__":
    print(password())
