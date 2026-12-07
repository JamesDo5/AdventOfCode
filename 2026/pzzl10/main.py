from collections import defaultdict


def press_num(screen:int, num:str):
    return int(str(screen) + num)

def press_mult(screen:int, num:str):
    return screen * int(num)

def press_div(screen:int, num:str):
    return int(screen / int(num))

def press_trns(screen:int, expr:str):
    prsd = expr.split('->')
    replaced = ''
    for c in str(screen):
        if c == prsd[0]:
            replaced += prsd[1]
        else:
            replaced += c
    return int(replaced)

def press_oct(screen:int):
    # Will I come back and actually implement decimal to octal peeling each digit off? Probably not.
    the_octal_str = f"{screen:o}"
    return int(the_octal_str)

def press_bksp(screen:int):
    if int(screen / 10) >= 1:
        return int(str(screen)[:-1])
    return 0


def do_num_op(screen:int, operation:str, number:str):
    match operation:
        case "num": return press_num(screen, number)
        case "mult": return press_mult(screen, number)
        case "div": return press_div(screen, number)
        case "trns": return press_trns(screen, number)
        case _:
            print("Hello!? Is anyone in there?",operation,".")
            return 0

def do_weird_op(screen:int, operation:str):
    match operation:
        case "oct": return press_oct(screen)
        case "bksp": return press_bksp(screen)
        case _:
            print("Hello!? Is anyone in there 2?",operation,".")
            return 0


def sum_reachable():
    with open('../pzzl9/input.txt', 'r') as file:
        line = file.readline().strip()

    op2num = defaultdict(list)
    for btn_raw in line.split(' '):
        btn_ra = btn_raw[1:-1]
        if btn_ra[0].isnumeric() and '->' not in btn_ra:
            op2num['num'].append(btn_ra)
        elif btn_ra[0].isnumeric():
            op2num['trns'].append(btn_ra)
        elif btn_ra[0] == '*':
            op2num['mult'].append(btn_ra[1:])
        elif btn_ra[0] == '/':
            op2num['div'].append(btn_ra[1:])
        elif btn_ra[0] == 'o':
            op2num['oct'] = ['1']
        elif btn_ra[0] == 'b':
            op2num['bksp'] = ['1']
        else:
            print('Umm... what?',btn_ra,'from',btn_raw,".")
    print(op2num)

    seen = set({0})
    while True:
        new_seen = set()
        for scrn in seen:
            for op,nums in op2num.items():
                if op in ['oct','bksp'] and int(do_weird_op(scrn,op) / 10000) == 0: 
                    new_seen.add(do_weird_op(scrn,op))
                elif op in ['num','mult','div','trns']:
                    for num in nums:
                        if int(do_num_op(scrn,op,num) / 10000) == 0:
                            new_seen.add(do_num_op(scrn,op,num))
                elif op not in ['num','mult','div','trns','oct','bksp'] :
                    print("Invalid operation:\n",op,"\n.")
                
        if new_seen - seen == set({}):
            break
        # There is some optimization here to only use intersection w prev round for next round
        seen = seen.union(new_seen)

    # print(seen)
    return sum([x for x in seen])

        
if __name__ == "__main__":
    print(sum_reachable())
