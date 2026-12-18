from collections import defaultdict

def password():
    node2conns = defaultdict(set)
    with open("input.txt", 'r') as file:
        seed = file.readline().strip()[6:]
        pw_start = int(file.readline().strip()[15:])
        pw_len = int(file.readline().strip()[17:])

    pw = str(seed)
    i = 0
    while len(pw) < pw_start+pw_len:
        pw = pw + pw[i:i+i+1][::-1]
        i += 1

    return pw[pw_start-1:pw_start+pw_len-1]
        
if __name__ == "__main__":
    print(password())
