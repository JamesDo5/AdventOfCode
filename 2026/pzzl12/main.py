from collections import defaultdict
# Day 6: Obscured Airfield

def middl(orientation):
    node2conns = defaultdict(set)
    with open("../pzzl11/input.txt", 'r') as file:
        for line in file:
            l = line.strip()
            k = l.split('-')[0]
            for v in l.split('-')[1].split(','):
                node2conns[k].add(v)
                node2conns[v].add(k)
    
    degree2nodes = defaultdict(set)
    for node,conns in node2conns.items():
        degree2nodes[len(conns)].add(node)
    
    # Build top edge DETERMINISTICALLY
    prev_node = sorted(list(degree2nodes[2]))[orientation]
    top_row = [prev_node]
    nxt_node= sorted(list(node2conns[prev_node]))[0]
    top_row.append(nxt_node)
    prev_node = nxt_node
    while prev_node in degree2nodes[3] and prev_node not in degree2nodes[2]:
        the_potential_nxts = set(node2conns[prev_node])
        nxt_node= ""
        for nxt_cand in the_potential_nxts:
            if nxt_cand in degree2nodes[3].union(degree2nodes[2]) and nxt_cand != top_row[-2]:
                nxt_node= nxt_cand
                break
        top_row.append(nxt_node)
        prev_node = nxt_node

    print(top_row)

    # Build the next row below it
    the_whole_thing = [top_row]
    for i in range(1,int((len(top_row)-1)/2)+1):
        other_conns_for_startnode = {the_whole_thing[i-1][1],the_whole_thing[i-2][0]} if i > 1 else {the_whole_thing[i-1][1]}
        start_node = set(node2conns[ the_whole_thing[i-1][0] ]).difference(other_conns_for_startnode).pop()
        next_row = [start_node]
        for j in range(1,len(top_row)):
            prevnode_conns = node2conns[next_row[j-1]]
            abovenode_conns = set(node2conns[the_whole_thing[i-1][j]])
            abovenode_conns.remove(the_whole_thing[i-1][j-1])
            next_row.append(prevnode_conns.intersection(abovenode_conns).pop())
        print(next_row)

        the_whole_thing.append(next_row)

    if '2' in the_whole_thing[29]:
        print('this is us')
    
    return the_whole_thing
        
if __name__ == "__main__":
    # My input is a 41x41 grid (Node degrees:count 4:1521, 3:156, 2:4, total 1681)
    print(middl(0))
    print(middl(1))
    print(middl(2))
    print(middl(3))
