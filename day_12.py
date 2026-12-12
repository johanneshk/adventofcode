import pandas as pd
import itertools as itr
import math
from heapq import heapify, heappop, heappush


with open("input_day_12.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

rooms_recursive = {}
rooms_mundane = {}
room_lines = []
cur_room = None
for line in lines:
    if 'Room' in line:
        if cur_room:
            size = len(room_lines[0])
            rooms_recursive[cur_room] = pd.DataFrame([list(l) for l in room_lines[:size]])
            rooms_mundane[cur_room] = pd.DataFrame([list(l) for l in room_lines[size:]])
        cur_room = line.split(' ')[1].replace('"','').replace(':','')
        room_lines = []
    else:
        if line:
            room_lines.append(line)
rooms_recursive[cur_room] = pd.DataFrame([list(l) for l in room_lines[:size]])
rooms_mundane[cur_room] = pd.DataFrame([list(l) for l in room_lines[size:]])

# compute grid size
room_size = rooms_recursive['T'].shape[0]
final_size = room_size**10

# for each room, compute shortest path between each possible entry/exit
# each room has entry/exit in the very middle of the wall
doors = {
    'N': (0,room_size//2), #N
    'E': (room_size//2,room_size-1), #E
    'S': (room_size-1,room_size//2), #S
    'W':(room_size//2,0), #W
}
directions = [(-1, 0),(1,0), (0,-1), (0,1)]
def get_graph(room):
    graph = {}
    for row in range(room.shape[0]):
        for col in range(room.shape[1]):
            val = room.at[row, col]
            if val == '.':
                graph[(row, col)] = []
                for direction in directions:
                    if row+direction[0] < 0 or row+direction[0] == room.shape[0] or col + direction[1] < 0 or col + direction[1] == room.shape[1]:
                        continue
                    val_dir = room.at[row+direction[0], col + direction[1]]
                    if val_dir == '.':
                        graph[(row, col)].append((row+direction[0], col + direction[1]))
    return graph

def find_shortest_path(graph, start, end, path=[]):
        path = path + [start]
        if start == end:
            return path
        if not start in graph:
            return None
        shortest = None
        for node in graph[start]:
            if node not in path:
                newpath = find_shortest_path(graph, node, end, path)
                if newpath:
                    if not shortest or len(newpath) < len(shortest):
                        shortest = newpath
        return shortest
distance_per_room_by_level = {0: {}}
for room_name, room_df in rooms_mundane.items():
    distance_per_room_by_level[0][room_name] = {}
    graph = get_graph(room_df)
    for from_dir, to_dir in itr.combinations(doors.items(), 2):
        path = find_shortest_path(graph, from_dir[1], to_dir[1])
        distance_per_room_by_level[0][room_name][(from_dir[0],to_dir[0])] = len(path)-1 if not path is None else math.inf
        distance_per_room_by_level[0][room_name][(to_dir[0],from_dir[0])] = len(path)-1 if not path is None else math.inf

direction_sides = {
    'N': 'S',
    'S': 'N',
    'E': 'W',
    'W': 'E',
}
direction_steps =  {
    'N': (-1,0),
    'S': (1,0),
    'E': (0,1),
    'W': (0,-1),
}

# https://www.datacamp.com/tutorial/dijkstra-algorithm-in-python
def shortest_distances(graph, source):
    # Initialize the values of all nodes with infinity
    distances = {node: math.inf for node in graph}
    distances[source] = 0  # Set the source value to 0

    # Initialize a priority queue
    pq = [(0, source)]
    heapify(pq)

    # Create a set to hold visited nodes
    visited = set()

    while pq:  # While the priority queue isn't empty
        current_distance, current_node = heappop(pq)

        if current_node in visited:
            continue 
        visited.add(current_node)

        for neighbor, weight in graph[current_node].items():
            # Calculate the distance from current_node to the neighbor
            tentative_distance = current_distance + weight
            if tentative_distance < distances[neighbor]:
                distances[neighbor] = tentative_distance
                heappush(pq, (tentative_distance, neighbor))
    return distances


def expand_room(room_df, distance_per_room):
    graph = {}
    for row in range(room_df.shape[0]):
        for col in range(room_df.shape[1]):
            room_name = room_df.at[row, col]
            distances = distance_per_room[room_name]
            
            for direction_from in doors.keys():
                graph[((row, col), direction_from)] = {}
                # inside room edges
                for direction_to in doors.keys():     
                    if direction_from == direction_to:
                        continue               
                    if distances[(direction_from, direction_to)] != math.inf:
                        graph[((row, col), direction_from)][((row,col),direction_to)] = distances[(direction_from, direction_to)]
                
                # edges to neighboors
                new_row, new_col = (row+direction_steps[direction_from][0], col+direction_steps[direction_from][1])
                if not (new_row < 0 or new_row > room_df.shape[0]-1 or new_col < 0 or new_col > room_df.shape[1]-1):
                    graph[((row, col), direction_from)][((new_row, new_col), direction_sides[direction_from])] = 1
    
    # find shortest distances between each door
    door_distances = {}
    for from_dir in doors.items():
        path = shortest_distances(graph, tuple(reversed(from_dir)))
        for to_dir in doors.items():
            if from_dir == to_dir:
                continue
            door_distances[from_dir[0], to_dir[0]] = path[tuple(reversed(to_dir))]
        
    return door_distances

                
room_df = rooms_recursive['T']      
door_distances = expand_room(room_df, distance_per_room_by_level[0])



for expansion in range(9):
    print(expansion)
    distance_per_room_by_level[expansion+1] = {}
    for room_name, room_df in rooms_recursive.items():
        distance_per_room_by_level[expansion+1][room_name] = expand_room(room_df, distance_per_room_by_level[expansion])
print(distance_per_room_by_level[9]['T'][('W','E')])
