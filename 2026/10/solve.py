#!/usr/bin/python3
"""AOC 10th day."""
import sys
from collections import Counter, defaultdict
import functools
import operator
from collections import deque

class Vec2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vec2D(self.x + other.x, self.y + other.y)
    
    def scale(self, scalar):
        return Vec2D(self.x * scalar, self.y * scalar)   
    
    def copy(self):
        return Vec2D(self.x, self.y)
    
    def __str__(self):
        return f"({self.x},{self.y})"
    
    def __repr__(self):
        return f"({self.x},{self.y})"
    
    def __hash__(self):
        return hash(f"{self.x}-{self.y}")
    
    def __eq__(self, other):
        if isinstance(other, Vec2D):
            return self.x == other.x and self.y == other.y
        
    def taxicabDistance(self, other):
        return abs(self.x-other.x) + abs(self.y-other.y)
    
steps = {
  "↑": (0, -1),
  "←": (-1, 0),
  "→": (1, 0), 
  "↓": (0, 1)
}

def flat_index(x, y, W):
    return y * W + x

def get_adjacency_map(array2D):
    W = len(array2D[0])
    adjacency_map = defaultdict(list)
    oob = lambda p, x: p.x < 0 or p.y < 0 or p.y > len(x)-1 or p.x > len(x[0])-1        
    for iy, row in enumerate(array2D):
        for ix, tile in enumerate(row):
            if tile == "#":
                continue
            node = Vec2D(ix, iy)
            for d, v in steps.items():
                next_node = node + Vec2D(*v)
                if oob(next_node, array2D):
                    continue
                if array2D[next_node.y][next_node.x] != "#":
                    adjacency_map[flat_index(node.x, node.y, W)].append(flat_index(next_node.x, next_node.y, W))
    return adjacency_map

def possiblePaths(array2D, start, target):  # DFS with pruning
    adjacency_map = get_adjacency_map(array2D)
    results = []
    path = list()
    visited = set()
    W = len(array2D[0])

    start = flat_index(*start, W)
    target = flat_index(*target, W)
    
    stack = [start]
    
    while stack:
        node = stack.pop()
        
        if node is None:
            last = path.pop()
            visited.remove(last)
            continue
        
        path.append(node)
        visited.add(node)
        
        if node == target:
            results.append(path.copy())
            continue
            
        for adjacent in adjacency_map[node]:
            if adjacent not in visited:
                stack.append(None)
                stack.append(adjacent)
                
    return results

def apply_instruction(array2D, node, instruction):
    next_node = Vec2D(*node) + Vec2D(*instruction)
    if array2D[next_node.y][next_node.x] != "#":
        return (next_node.x, next_node.y)
    return node

def compare(pos, target):
    px, py = pos
    tx, ty = target
    return px == tx and py == ty

def broadcast_all(array2D, starts, targets):
    # BFS
    start_state = tuple(starts)
    queue = deque([(start_state, [])])
    visited = {start_state}

    while queue:
        positions, instructions = queue.popleft()

        if all(compare(pos, targets[i]) for i, pos in enumerate(positions)):
            return [instructions]

        for instruction in steps.values():
            new_positions = tuple(
                apply_instruction(array2D, pos, instruction) for pos in positions
            )
            if new_positions in visited:
                continue
            visited.add(new_positions)
            queue.append((new_positions, instructions + [instruction]))

    return []


def get_column(matrix, index):
    return [row[index] for row in matrix]

def get_columns(matrix):
    columns = []
    for i in range(0, len(matrix[0])):
        column = get_column(matrix, i)
        columns.append(column)
    return columns



def region_score(array2D):
    separator_idxs = []
    col_len = len(get_column(array2D, 0))
    for x, column in enumerate(get_columns(array2D)):
        counter = Counter(column)
        if counter["#"] == col_len:
            separator_idxs.append(x)
            
    pairs = {}
    for iy, row in enumerate(array2D):
        for ix, tile in enumerate(row):
            for i, sep in enumerate(separator_idxs):
                if i + 1 == len(separator_idxs):
                    continue
                if ix > sep and ix < separator_idxs[i+1]:
                    if tile == "@":
                        if sep not in pairs:
                            pairs[i] = ((ix,iy),None)
                    if tile == "S":
                        pairs[i] = (pairs[i][0], (ix,iy))
    
    lengths = []
    for robot, shelter in pairs.values():
        paths = possiblePaths(array2D, robot, shelter)
        shortest = min(paths, key=len)
        lengths.append(len(shortest)-1)
        
    return(functools.reduce(operator.add, lengths)) 

def region_broadcast(array2D):
    separator_idxs = []
    col_len = len(get_column(array2D, 0))
    for x, column in enumerate(get_columns(array2D)):
        counter = Counter(column)
        if counter["#"] == col_len:
            separator_idxs.append(x)
            
    pairs = {}
    for iy, row in enumerate(array2D):
        for ix, tile in enumerate(row):
            for i, sep in enumerate(separator_idxs):
                if i + 1 == len(separator_idxs):
                    continue
                if ix > sep and ix < separator_idxs[i+1]:
                    if tile == "@":
                        if sep not in pairs:
                            pairs[i] = ((ix,iy),None)
                    if tile == "S":
                        pairs[i] = (pairs[i][0], (ix,iy))
    
    lengths = []
    starts = []
    shelters = []
    for value in pairs.values():
        start, shelter = value
        starts.append(start)
        shelters.append(shelter)
    results = broadcast_all(array2D, starts, shelters)
    shortest = min(results, key=len)
    print(len(shortest))
    return len(shortest)

def pt1(regions):
    results = []
    for region in regions:
        results.append(region_score(region))
    print(functools.reduce(operator.mul, results)) 

def pt2(regions):
    results = []
    for region in regions:
        results.append(region_broadcast(region))
    print(functools.reduce(operator.mul, results)) 

def main(input_file):
    regions = [] #array of 2D arrays
    index = 0
    while True:
        array2D = []
        idx = 0
        for row in input_file.read().splitlines():
            if len(row.strip()) == 0:
                index += 1
                regions.append(array2D.copy())
                array2D = []
                idx = 0
                continue
            array2D.append([])
            for value in row:
                array2D[idx].append(value)
            idx+=1
        regions.append(array2D.copy())
        break
    input_file.close()
    pt1(regions)
    pt2(regions)
                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))