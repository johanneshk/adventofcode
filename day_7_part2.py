import pandas as pd
import numpy as np
from tqdm import tqdm
import numpy as np


with open("input_day_7.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

locations = set()
instructions = {
    'is at': {},
    'between': [],
    'shovel': [],
    'from': [],
}
min_coord_y, min_coord_x, min_shift_y, min_shift_x = 10e100, 10e100, 10e100, 10e100, 
max_coord_y, max_coord_x, max_shift_y, max_shift_x = 0, 0, 0, 0

for line in lines:
    if 'is at' in line:
        loc = line.split(' ')[0]
        coords = tuple(list(map(int, line.split(' ')[-1].split(','))))
        min_coord_x = min(min_coord_x, coords[0])
        min_coord_y = min(min_coord_y, coords[1])
        max_coord_x = max(max_coord_x, coords[0])
        max_coord_y = max(max_coord_y, coords[1])

        instructions['is at'][loc] = coords
        locations.add(loc)
    elif 'between' in line:
        loc1 = line.split(' ')[0]
        loc2 = line.split(' ')[-1]
        loc3 = line.split(' ')[-3]
        instructions['between'].append((loc1, loc2, loc3))
        locations.add(loc1)
        locations.add(loc2)
        locations.add(loc3)
    elif 'from' in line:
        loc1 = line.split(' ')[0]
        loc2 = line.split(' ')[-1]
        shift = tuple(list(map(int, line.split(' ')[2].split(','))))
        min_shift_x = min(min_shift_x, shift[0])
        min_shift_y = min(min_shift_y, shift[1])
        max_shift_x = max(max_shift_x, shift[0])
        max_shift_y = max(max_shift_y, shift[1])
        instructions['from'].append((loc1, loc2, shift))
        locations.add(loc1)
        locations.add(loc2)
    else:
        raise RuntimeError

# Ax = b
# x = (x1, y1, x2, y2, ...)
x = []
for location in locations:
    x.extend([f"X_{location}", f"Y_{location}"])
A = []
b = []

# is at rules
for loc, (X, Y) in instructions['is at'].items():
    index_x = x.index(f"X_{loc}")
    index_y = index_x +1
    row = [0]*len(x)
    row[index_x] = 1
    A.append(row)
    row = [0]*len(x)
    row[index_y] = 1
    A.append(row)
    b.extend([X,Y])

# between rules
for loc1, loc2, loc3 in instructions['between']:
    index_1_x = x.index(f"X_{loc1}")
    index_2_x = x.index(f"X_{loc2}")
    index_3_x = x.index(f"X_{loc3}")
    # x
    row = [0]*len(x)
    row[index_1_x] = 1
    row[index_2_x] = -.5
    row[index_3_x] = -.5
    A.append(row)
    # y
    row = [0]*len(x)
    row[index_1_x+1] = 1
    row[index_2_x+1] = -.5
    row[index_3_x+1] = -.5
    A.append(row)
    b.extend([0,0])

# from rules
for loc1, loc2, shift in list(instructions['from']):
    index_1_x = x.index(f"X_{loc1}")
    index_2_x = x.index(f"X_{loc2}")

    row = [0]*len(x)
    row[index_1_x] = 1
    row[index_2_x] = -1
    b.append(shift[0])
    A.append(row)

    row = [0]*len(x)
    row[index_1_x+1] = 1
    row[index_2_x+1] = -1
    b.append(shift[1])
    A.append(row)

x_res = np.linalg.lstsq(A, b)

print(x_res[0][x.index(f"X_X")], x_res[0][x.index(f"Y_X")])
