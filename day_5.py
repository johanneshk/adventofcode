import itertools as itr
from tqdm import tqdm
from tqdm.contrib.concurrent import process_map
operations = ['9', '0->2', '1->9', '*7', 'bksp', '/2', '*8', '4', 'oct']
#operations = ['9', '*9', '/2', '1->9', 'oct', 'bksp']
#operations = ['A', 'B', 'C']
# at most three presses



distinct_numbers = set()
for nb_presses in range(1,4):
    for ops in itr.product(operations, repeat=nb_presses):
        nb = 0
        for op in ops:
            if op == 'bksp':
                new = str(nb)[:-1]
                if new == '':
                    nb = 0
                else:
                    nb = int(new)
            elif op == 'oct':
                nb = int(oct(nb)[2:])
            elif '*' == op[0]:
                nb = int(nb * int(op[1:]))
            elif '/' == op[0]:
                nb = int(nb/int(op[1:]))
            elif '->' in op:
                from_val, to_val = op.split('->')
                nb = int(str(nb).replace(str(from_val), str(to_val)))
            else:
                number = int(op)
                nb = int(str(nb)+str(number))
        distinct_numbers.add(nb)

print(sum(distinct_numbers))



reached = set([0])
new_found = True
while new_found:
    new_found = set()
    for nb in reached:
        new = str(nb)[:-1]
        if new != '':
            new_found.add(int(new))
        new_found.add(int(oct(nb)[2:]))
        new_found.add(nb*7)
        new_found.add(nb*8)
        new_found.add(int(nb/2))
        new_found.add(int(str(nb).replace(str(0), str(2))))
        new_found.add(int(str(nb).replace(str(1), str(9))))
        new_found.add(int(str(nb)+str(4)))
        new_found.add(int(str(nb)+str(9)))

        new_found = set(i for i in new_found if i < 10000)
        

    if len(reached.union(new_found)) > len(reached):
        reached = reached.union(new_found)
        new_found = True
    else:
        new_found = False
    
print(sum(reached))
