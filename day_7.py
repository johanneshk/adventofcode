import pandas as pd
import numpy as np
from tqdm import tqdm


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

change = True
#while (not 'SHOVEL' in instructions['is at']) or (not 'X' in instructions['is at']):
while change:
    change = False
    print(len(instructions['is at']), len(instructions['between']), len(instructions['from']))
    for loc1, loc2, loc3 in list(instructions['between']):
        if loc2 in instructions['is at'] and loc3 in instructions['is at']:
            coords_loc2 = instructions['is at'][loc2]
            coords_loc3 = instructions['is at'][loc3]
            instructions['is at'][loc1] = (
                coords_loc2[0] + (coords_loc3[0] - coords_loc2[0])/2,
                coords_loc2[1] + (coords_loc3[1] - coords_loc2[1])/2,
            )
            instructions['between'].remove((loc1, loc2, loc3))
            change = True
        elif sum((l in instructions['is at'] for l in [loc1, loc2, loc3])) > 1:
            coords_loc1 = instructions['is at'][loc1]
            if loc2 in instructions['is at']:
                coords_loc2 = instructions['is at'][loc2]
                instructions['is at'][loc3] = (
                    2*coords_loc1[0] - coords_loc2[0],
                    2*coords_loc1[1] - coords_loc2[1],
                )
                instructions['between'].remove((loc1, loc2, loc3))
                change = True
            elif loc3 in instructions['is at']:
                coords_loc3 = instructions['is at'][loc3]
                instructions['is at'][loc2] = (
                    2*coords_loc1[0] - coords_loc3[0],
                    2*coords_loc1[1] - coords_loc3[1],
                )
                instructions['between'].remove((loc1, loc2, loc3))
                change = True
            else:
                raise RuntimeError            
    for loc1, loc2, shift in list(instructions['from']):
        if loc2 in instructions['is at']:
            coords_loc2 = instructions['is at'][loc2]
            instructions['is at'][loc1] = (
                coords_loc2[0] + shift[0],
                coords_loc2[1] + shift[1],
            )
            instructions['from'].remove((loc1, loc2, shift))
            change = True
        elif loc1 in instructions['is at']:
            coords_loc1 = instructions['is at'][loc1]
            instructions['is at'][loc2] = (
                coords_loc1[0] - shift[0],
                coords_loc1[1] - shift[1],
            )
            instructions['from'].remove((loc1, loc2, shift))
            change = True

print(instructions['is at']['SHOVEL'])
#print(instructions['is at']['X'])
