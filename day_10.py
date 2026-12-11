import pandas as pd
import math

with open("input_day_10_test.txt", 'r') as f:
    lines = f.readlines()
lines = [l.strip() for l in lines]

mazes = []
maze = []
for line in lines:
    if line:
        maze.append(line)
    else:
        mazes.append(pd.DataFrame([list(l) for l in maze]))
        maze=[]
mazes.append(pd.DataFrame([list(l) for l in maze]))



# for each robot, compute the shortest path to each reachable shelter
directions = [(-1, 0),(1,0), (0,-1), (0,1)] # up, down, left, right
path_tiles = set(('@', '.', 'S'))
def get_graph(maze):
    graph = {}
    for row in range(maze.shape[0]):
        for col in range(maze.shape[1]):
            val = maze.at[row, col]
            if val in path_tiles:
                graph[(row, col)] = []
                for direction in directions:
                    val_dir = maze.at[row+direction[0], col + direction[1]]
                    if val_dir in path_tiles:
                        graph[(row, col)].append((row+direction[0], col + direction[1]))
    return graph

def find_all_paths(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]
    if not start in graph:
        return []
    paths = []
    for node in graph[start]:
        if node not in path:
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

def find_shortest_path(graph, start, end):
        dist = {start: [start]}
        q = deque(start)
        while len(q):
            at = q.popleft()
            for next in graph[at]:
                if next not in dist:
                    dist[next] = [dist[at], next]
                    q.append(next)
        return dist.get(end)

def find_robots_and_shelters(maze):
    robots = set()
    shelters = set()
    for row in range(maze.shape[0]):
        for col in range(maze.shape[1]):
            val = maze.at[row, col]
            if val == '@':
                robots.add((row, col))
            elif val == 'S':
                shelters.add((row, col))
    return robots, shelters


fewest_instructions = []
for maze in mazes:
    graph = get_graph(maze)
    robots, shelters = find_robots_and_shelters(maze)

    robot_paths = {r: {} for r in robots}
    for robot in robots:
        for shelter in shelters:
            paths = find_all_paths(graph, robot, shelter)
            if paths:
                robot_paths[robot] = paths
    
    if all(len(p) == 1 for r, p in robot_paths.items()):
        nb_instructions = sum(len(p[0])-1 for r, p in robot_paths.items())
        fewest_instructions.append(nb_instructions)

    else:
        raise RuntimeError

print(math.prod(fewest_instructions))
