import pandas as pd
import numpy as np
from tqdm import tqdm


with open("input_day_6.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

connections = []
min_val = 1e10
max_val = 0
edges = []
unique_values = set()
for line in lines:
    from_id = int(line.split('-')[0])
    to_ids = list(map(int, line.split('-')[1].split(',')))
    vals = (from_id, *to_ids)
    unique_values = unique_values.union(vals)
    connections.append(vals)
    for to_id in to_ids:
        edges.append((from_id, to_id))

def find_connection_ids(from_id, edges):
    connecting_ids = set()
    for edge in edges:
        if from_id in edge:
            connecting_ids = connecting_ids.union(edge)
    connecting_ids.discard(from_id)
    return connecting_ids

# find corners: only 2 connecting ids
connection_map = {}
corner_ids = set()
wall_ids = set()
inner_ids = set()
for from_id in unique_values:
    connection_map[from_id] = find_connection_ids(from_id, edges)
    if len(connection_map[from_id]) == 2:
        corner_ids.add(from_id)
    elif len(connection_map[from_id]) == 3:
        wall_ids.add(from_id)
    elif len(connection_map[from_id]) == 4:
        inner_ids.add(from_id)
    else:
        raise RuntimeError

# build 1st wall / boundary

def find_next_id_on_wall(wall, connection_map, walls):
    connecting_ids = connection_map[wall[-1]]
    all_wall_ids = list()
    for w in walls:
        all_wall_ids.extend(w)
    for to_id in connecting_ids:
        if to_id in wall:
            continue
        if to_id in all_wall_ids and not to_id in corner_ids:
            continue
        if to_id in wall_ids or to_id in corner_ids:
            return to_id


walls = []
for edge_id in corner_ids:
    wall = [edge_id]
    other_corners = corner_ids.difference((edge_id,))
    to_id = None
    while not to_id in other_corners:
        to_id = find_next_id_on_wall(wall, connection_map, walls)
        if to_id is None:
            raise RuntimeError
        wall.append(to_id)
    walls.append(wall)

edge_length = len(walls[0])


sequenced_corners = [walls[0][0]]

def find_next_corner(sequenced_corners, walls):
    for wall in walls:
        edge1, edge2 = wall[0], wall[-1]
        if (edge1 in sequenced_corners) != (edge2 in sequenced_corners):
            if not edge1 in sequenced_corners:
                sequenced_corners.append(edge1)
                return sequenced_corners
            else:
                sequenced_corners.append(edge2)
                return sequenced_corners
            
for i in range(3):
    sequenced_corners = find_next_corner(sequenced_corners, walls)
sorted_walls = []
for i in range(4):
    start_corner = sequenced_corners[i]
    end_corner = sequenced_corners[(i+1)%4]
    for wall in walls:
        if start_corner in wall and end_corner in wall:
            break
    walls.remove(wall)
    if wall[0] == start_corner:
        sorted_walls.append(wall)
    elif wall[0] == end_corner:
        sorted_walls.append(list(reversed(wall)))
    else:
        raise RuntimeError

df = pd.DataFrame([[0]*edge_length]*edge_length)
for i in range(edge_length):
    df.at[0,i] = sorted_walls[0][i]
    df.at[i, edge_length-1]= sorted_walls[1][i]
    df.at[edge_length-1, i]= list(reversed(sorted_walls[2]))[i]
    df.at[i,0]= list(reversed(sorted_walls[3]))[i]

# now fill in from the edges
for j in range(0, edge_length-1):
    for i in range(1, edge_length-1):
        connecting_ids = connection_map[df.at[i,j]]
        connecting_ids.discard(df.at[i-1,j])
        if j>0:
            connecting_ids.discard(df.at[i,j-1])
        connecting_ids.discard(df.at[i+1,j])
        assert len(connecting_ids) == 1
        df.at[i, j+1] = connecting_ids.pop()

print(df.at[20,20])
    
# part2
# 1 -> 47,30
# 2 -> 29,59
# 3 -> 56,35

# df = df[df.columns[::-1]]
# df = df.iloc[::-1]
# df = df.transpose()
df = df.transpose().iloc[::-1, ::-1]
df.index = range(41)
df.columns = range(41)


cur_coords = {}
for i in range(edge_length-1):
    for j in range(edge_length-1):
        if df.at[i,j] in [1,2,3, 2026]:
            cur_coords[int(df.at[i,j])] = (i,j)

target_coords = {
    1: (47,30),
    2: (29,59),
    3: (56,35)
}


for i in [1,2,3,2026]:
    print(i, cur_coords[i])

# i=1
# print()
# print(target_coords[i][0]-target_coords[i+1][0], target_coords[i][1]-target_coords[i+1][1])
# print('--')
# print(cur_coords[i][0]-cur_coords[i+1][0], cur_coords[i][1]-cur_coords[i+1][1])
# print()
# print(target_coords[i][0]-target_coords[i+2][0], target_coords[i][1]-target_coords[i+2][1])
# print('--')
# print(cur_coords[i][0]-cur_coords[i+2][0], cur_coords[i][1]-cur_coords[i+2][1])
# print()
# print(target_coords[i+1][0]-target_coords[i+2][0], target_coords[i+1][1]-target_coords[i+2][1])
# print('--')
# print(cur_coords[i+1][0]-cur_coords[i+2][0], cur_coords[i+1][1]-cur_coords[i+2][1])
# print()

print(cur_coords[2026][0]+20, cur_coords[2026][1]+26)