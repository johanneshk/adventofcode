import pandas as pd
import math

with open("input_day_11.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

re_arranged_lines = []
for line in lines:
    if 'if' in line:
        index = line.index('if')

        line = line[index:] +': ' + line[:index-1]
    re_arranged_lines.append(line)



acc = 2026
for i,line in enumerate(re_arranged_lines):
    exec(line)
print(acc)
