import pandas as pd
from tqdm import tqdm


with open("input_day_3.txt", 'r') as f:
    lines = f.readlines()

lines_numeric = []
for line in lines:
    line = line.strip().replace('.', '0').replace('#', '1')
    lines_numeric.append(map(int, line))
df = pd.DataFrame(lines_numeric)

# i,j; i+x,j, i+x,j+x; i,j+x all =1
# collect all indices with 1 and 'solve' for x?
indices = []
for i in range(df.shape[0]):
    for j in range(df.shape[1]):
        if df.iloc[i,j] == 1:
            indices.append((i,j))
indices = set(indices)
nb_squares_aligned = 0
for index in indices:
    i = index[0]            
    j = index[1]
    for x in range(len(df)-max(i,j)):
        corner_1 = (i+x+1, j)
        corner_2 = (i+x+1, j+x+1)
        corner_3 = (i, j+x+1)
        if corner_1 in indices and corner_2 in indices and corner_3 in indices:
            nb_squares_aligned += 1
print(nb_squares_aligned)


nb_squares_rotated = 0
for index in tqdm(indices):
    i = index[0]            
    j = index[1]
    for x in range(len(df)):
        for y in range(len(df)):
            corner_1 = (i+x+1, j+y+1)
            corner_2 = (corner_1[0]-(y+1), corner_1[1]+x+1)
            corner_3 = (corner_2[0]-(x+1), corner_2[1]-(y+1))
            if corner_1 in indices and corner_2 in indices and corner_3 in indices:
                nb_squares_rotated += 1
print(nb_squares_rotated)
print(nb_squares_aligned+nb_squares_rotated)
