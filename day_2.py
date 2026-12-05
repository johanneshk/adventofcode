import pandas as pd

with open("input_day_2.txt", 'r') as f:
    lines = f.readlines()
line = lines[0].strip()
sequences = {
    'r': 'roygbv',
    'o': 'oygbvr',
    'y': 'ygbvro',
    'g': 'gbvroy',
    'b': 'bvroyg',
    'v': 'vroygb',
}

length = 0
cur_pos='r'

for char in line:
    print(char)
    sequence = sequences[cur_pos]
    index = sequence.index(char)
    if index == 0:
        length += 6
    else:
        length += index
    cur_pos = char
print("part 1", length)

# part two
value_counts = pd.Series(list(line)).value_counts()
length = 6 * value_counts['r'] + 5 + 6 * (value_counts['v'] -1) + 4 + 6*(value_counts['g'] -1) + 5 +  6 * (value_counts['y'] -1) + 5 +  6 * (value_counts['o'] -1)
print("part2", length)

    
