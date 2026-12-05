import pandas as pd
import numpy as np
from tqdm import tqdm


with open("input_day_4.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]
# possible: r, o, y, g, b, v, ?


nb_instructions = 0
# for sequence in lines:
for sequence in tqdm(lines):
    found = False
    for instr_length in range(1, len(sequence)+1):
        n_groups = int(np.ceil(len(sequence)/instr_length))
        groups = []
        columns = {i: set() for i in range(instr_length)}
        for i in range(n_groups):
            groups.append(
                sequence[i*instr_length:i*instr_length+ instr_length].ljust(instr_length, '?')
                )
            for j in range(instr_length):
                columns[j].add(groups[i][j])
                columns[j].discard('?')
        
        if all(len(columns[i]) == 1 or len(columns[i]) == 0 for i in range(instr_length)):
            # print(sequence, instr_length)
            # print('\n'.join(groups))
            # print(columns)
            # print()
            nb_instructions += instr_length
            found = True
            break
    if not found:
        raise RuntimeError
                    
print(nb_instructions)
    






# r ? ? ? g ? -> 3 instructions
# 0 6 6 6 3 6

# 1 0 0 0 0 0 r
# 0 0 0 0 0 0 0
# 0 0 0 0 0 0 y
# 0 0 0 0 1 0 g
# 0 0 0 0 0 0 b
# 0 0 0 0 0 0 v
# 0 1 1 1 0 1 ?
# nb_instructions = 0
# known = 0
# unknown = 0
# for sequence in lines:
# #for sequence in tqdm(lines):
#     chars = set(sequence)
#     if len(chars) == 1 or (len(chars) == 2 and '?' in chars):
#         nb_instructions += 1
#         known += 1
#     elif not '?' in chars:
#         if len(chars) == len(sequence):
#             nb_instructions += len(sequence)
#             known += 1
#         else:
#             nb_instructions += len(sequence)
#             known += 1
#     elif len(sequence) == 3:
#         if sequence[0] == '?' or sequence[2] == '?':
#             nb_instructions += 2
#         elif sequence[1] == '?':
#             nb_instructions += 3
#         known += 1
#     elif not '?' in sequence.strip('?'):
#         nb_instructions += len(sequence.strip('?')) 
#         known += 1
#     else:
#         unknown += 1
#         print(sequence)
        
