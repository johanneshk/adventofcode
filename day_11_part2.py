import pandas as pd
import math
from tqdm import tqdm

with open("input_day_11.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

re_arranged_lines = []
for line in lines:
    if 'if' in line:
        index = line.index('if')

        line = line[index:] +': ' + line[:index-1]
    re_arranged_lines.append(line)

def merge_ranges(new_ranges):
    ranges = sorted(new_ranges, key=lambda r: (r[0], r[1]))
    merged = [list(ranges[0])]
    for start, end in ranges[1:]:
        if start <= merged[-1][1]+1:          # overlaps (or touches) previous range
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

ranges_in_step = [[(2026, 2026)]]
for i, line in tqdm(enumerate(reversed(re_arranged_lines))):
    reverse_line = line.replace('+ -','- ').replace('+','XXX').replace(' - ',' + ').replace('XXX', '-')
    new_ranges = []
    if not 'if' in line:
        for lower, upper in ranges_in_step[i]:
            if line.split(' = ')[1][:3] == 'acc':
                acc = lower
                exec(reverse_line)
                new_lower = acc
                acc = upper
                exec(reverse_line)
                new_upper = acc
            elif line.split(' = ')[1][-3:] == 'acc': # 'acc = 3937 - acc'
                #reverse_line = line.replace('+ -','- ')
                if ' + ' in line:
                    raise RuntimeError
                acc = upper
                exec(line)
                new_lower = acc
                acc = lower
                exec(line)
                new_upper = acc
            else:
                raise RuntimeError
            new_ranges.append([new_lower, new_upper])
        ranges_in_step.append(new_ranges)
        if any(l>u for l,u in new_ranges):
            raise RuntimeError
    else:
        computation = 'value'+ line.split(':')[1].strip()[3:].replace('+ -','- ')   
        for lower, upper in ranges_in_step[i]:
            if computation.split(' = ')[1][:3] == 'acc': # value = acc + 48
                if ' + ' in computation:
                    nb = int(computation.split(' + ')[-1])
                    new_lower = lower-nb
                    new_upper = upper-nb
                elif ' - ' in computation: # 'value = acc - 8'
                    nb = int(computation.split(' - ')[-1])
                    new_lower = lower+nb
                    new_upper = upper+nb
                else:
                    raise RuntimeError
            elif computation.split(' = ')[1][-3:] == 'acc': # value = 4769 - acc
                if ' - ' in computation:
                    nb = int(computation.split(' = ')[1].split(' - ')[0])
                    new_upper = nb-lower
                    new_lower = nb-upper
                else:
                    raise RuntimeError                    
            else:
                raise RuntimeError
            
            if '<' in line.split(':')[0][2:]:  # ' acc < 2385'
                upper_limit = int(line.split(':')[0][2:].split('<')[1].strip())
                if new_lower < upper_limit:
                    new_upper = min(upper_limit-1, new_upper)
                    new_ranges.append([new_lower, new_upper])
                if upper >= upper_limit:
                    lower = max(upper_limit, lower)
                    new_ranges.append([lower, upper])
            elif '>' in line.split(':')[0][2:]:  # ' acc > 2380'
                lower_limit = int(line.split(':')[0][2:].split('>')[1].strip())
                if new_upper > lower_limit:
                    new_lower = max(lower_limit+1, new_lower)
                    new_ranges.append([new_lower, new_upper])
                if lower <= lower_limit:
                    upper = min(lower_limit, upper)
                    new_ranges.append([lower, upper])
            else:
                raise RuntimeError
        
        if any(l>u for l,u in new_ranges):
            raise RuntimeError
        #find consectutive ranges


        ranges_in_step.append(merge_ranges(new_ranges))     
        # if i+1 == 5:
        #     break       
    

nb_locations = 0
for r in ranges_in_step[-1]:
    nb_locations += (r[1]-r[0]+1)

print(nb_locations)


# test
# def execute_program(nb):
#     acc = nb
#     for i,line in enumerate(re_arranged_lines):
#         exec(line)
#     return acc

# found = []
# not_found = []
# for lower, upper in tqdm(ranges_in_step[-1]):
#     for i in range(upper-lower+1):
#         acc = lower+i
#         print(acc)
#         for i,line in enumerate(re_arranged_lines):
#             exec(line)
#         if not acc == 2026:
#             not_found.append(lower+i)
#         else:
#             found.append(lower+i)
