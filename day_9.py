import pandas as pd

with open("input_day_9_test.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

df = pd.DataFrame([list(l) for l in lines])

# tiles
# (upper, lower, left, right) -> True if blocked, False otherwise
# | -> no trace possible left or right (False, False, True, True)
# - -> no trace possible above or below (True, True, False, False)
# F -> no trace possible above or left (True, False, True, False)
# 7 -> no trace possible above or right (True, False, False, True)
# L -> no trace possible below or left (False, True, True, False)
# J -> no trace possible below or right (False, True, False, True)

tile_map = {
    (False, False, True, True): '|',
    (True, True, False, False): '-',
    (True, False, True, False): 'F',
    (True, False, False, True): '7',
    (False, True, True, False): 'L',
    (False, True, False, True): 'J',
}

tile_map_connection_available = {
    (True, True, False, False): '|',
    (False, False, True, True): '-',
    (False, True, False, True): 'F',
    (False, True, True, False): '7',
    (True, False, False, True): 'L',
    (True, False, True, False): 'J',
}


# scan through df and iteratively fill in traces

size = len(df)
new_found = True
while new_found:
    new_found = False
    for row in range(size):
        for col in range(size):
            val = df.at[row, col]
            if val == '.':
                # blocking
                upper_val = (df.at[row-1, col] if row > 0      else '#') in ('#', 'L', 'J')
                lower_val = (df.at[row+1, col] if row < size-1 else '#') in ('#', 'F', '7')
                left_val  = (df.at[row, col-1] if col > 0      else '#') in ('#', '7', 'J')
                right_val = (df.at[row, col+1] if col < size-1 else '#') in ('#', 'F', 'L')
                if (upper_val, lower_val, left_val, right_val) in tile_map:
                    df.at[row, col] = tile_map[(upper_val, lower_val, left_val, right_val)]
                    new_found = True
                # connection available at two sides
                upper_val = (df.at[row-1, col] if row > 0      else '#') in ('F', '7', '|')
                lower_val = (df.at[row+1, col] if row < size-1 else '#') in ('L', 'J', '|')
                left_val  = (df.at[row, col-1] if col > 0      else '#') in ('F', 'L', '-')
                right_val = (df.at[row, col+1] if col < size-1 else '#') in ('7', 'J', '-')
                if (upper_val, lower_val, left_val, right_val) in tile_map_connection_available:
                    df.at[row, col] = tile_map_connection_available[(upper_val, lower_val, left_val, right_val)]
                    new_found = True            
                # connection possible at exactly one side     
                upper_val = (df.at[row-1, col] if row > 0      else '#') in ('F', '7', '|', '.')
                lower_val = (df.at[row+1, col] if row < size-1 else '#') in ('L', 'J', '|', '.')
                left_val  = (df.at[row, col-1] if col > 0      else '#') in ('F', 'L', '-', '.')
                right_val = (df.at[row, col+1] if col < size-1 else '#') in ('7', 'J', '-', '.')
                if (upper_val, lower_val, left_val, right_val) in tile_map_connection_available:
                    df.at[row, col] = tile_map_connection_available[(upper_val, lower_val, left_val, right_val)]
                    new_found = True  

    print(df.melt().value.value_counts())  
    print()


print_time_map = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '#': 0,
    '.': 0
}
print_time = 0
for row in range(size):
    for col in range(size):
        print_time += print_time_map[df.at[row,col]]*(row+1+col*1000)
print(print_time)    



                    


