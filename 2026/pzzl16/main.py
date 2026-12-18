from collections import defaultdict
import math

def password():
    with open("input.txt", 'r') as file:
        seed = file.readline().strip()[6:]
        pw_start = int(file.readline().strip()[15:])
        pw_len = int(file.readline().strip()[17:])

    # Solved from n(n+1)/2
    steps = int(0.5* (math.sqrt((8 * (pw_start+pw_len)) + 1)-1) ) + 1
    print("steps",steps)
    pw = str(seed)
    i = 0
    while len(pw) < (steps*2)-1:
        pw = pw + pw[i:i+i+1][::-1]
        i += 1

    final_extension = pw[steps-1:steps+steps-1][::-1]
    print("pwlen",len(pw))
    print("final_extensionlen",len(final_extension))

    # n(n+1)/2 + seedlen
    finalext_starting_ind = ((steps*(steps+1))//2)-steps+len(seed)
    print("finalext_starting_ind",finalext_starting_ind)
    print("pw_start-1-finalext_starting_ind",pw_start-1-finalext_starting_ind)
    return final_extension[pw_start-1-finalext_starting_ind:pw_start-1+pw_len-finalext_starting_ind]
        
if __name__ == "__main__":
    print(password())
    # Not pbchwbsschgpbchw
    # Not gpbchwbsschgpbch
    # Not bpdschgpbchppbch

    # Password start: 1000000000000001267
    #                  999999998765257166
    #               +          1414213562
    #               = 1000000000179470728
