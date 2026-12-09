#!/usr/bin/python3
"""AOC 9th day."""
import sys
from queue import Queue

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

tiles = { # alternative symbol just for visualization 
  "|": "║",
  "-": "═",
  "L": "╚",
  "J": "╝",
  "7": "╗",
  "F": "╔",
  ".": " ",
  "S": "S"
}

connections = {
  "|": {"↑": ["7", "F", "|"], "↓": ["J", "L", "|"]},
  "-": {"←": ["-", "L", "F"], "→": ["-", "J", "7"]},
  "L": {"↑": ["7", "F", "|"], "→": ["-", "J", "7"]},
  "J": {"↑": ["7", "F", "|"], "←": ["-", "L", "F"]},
  "7": {"↓": ["J", "L", "|"], "←": ["-", "L", "F"]},
  "F": {"↓": ["J", "L", "|"], "→": ["-", "J", "7"]},
  "#": {},
  ".": {
      "↑": ["7", "F", "|"],
      "↓": ["J", "L", "|"],
      "←": ["-", "L", "F"],
      "→": ["-", "J", "7"]
      },
}

def print2D(array2D, alternate = False):
    for row in array2D:
        row_string = ''.join(str(tile) for tile in row)
        if alternate:
            for key, value in tiles.items():
                row_string = row_string.replace(key, value)
        print(row_string)

def findNextPointsCoords(origin_coord, origin_tile):
  """ function returns coordinates of possible moves from provided tile
      pass (x, y) tuple and tile symbol
  """
  availableDirections = connections[origin_tile]
  nextPoints = []
  for direction in availableDirections.keys():
      step = steps[direction]
      nextPoint = (origin_coord[0] + step[0],  origin_coord[1] + step[1])
      nextPoints.append(nextPoint)
  return nextPoints

def deduce_point(point: Vec2D, array2D):
    open_directions = {
        "↑": ["|", "7", "F", "."],
        "←": ["-", "L", "F", "."],
        "→": ["-", "J", "7", "."], 
        "↓": ["|", "L", "J", "."]
    }
    aplicableSteps = []
    for step in steps.items():
        try:
            toCheck = ""
            direction, vec = step
            vector = Vec2D(*vec)
            neighbour = point + vector
            if neighbour.x < 0 or neighbour.y < 0:
                continue
            toCheck = array2D[neighbour.y][neighbour.x]
            if toCheck in open_directions[direction]:
                aplicableSteps.append((step, toCheck))
        except IndexError:
            continue
    replacement = None
    if len(aplicableSteps) == 4 and len(list(filter(lambda x: x[1] == ".", aplicableSteps))) == 2:
        aplicableSteps = list(filter(lambda x: x[1] != ".", aplicableSteps))
    if len(aplicableSteps) == 3 and len(list(filter(lambda x: x[1] == ".", aplicableSteps))) == 1:
        aplicableSteps = list(filter(lambda x: x[1] != ".", aplicableSteps))
    if len(aplicableSteps) == 2:
        directions = list(map(lambda x: x[0][0], aplicableSteps))
        if "←" in directions and "→" in directions:
            replacement = "-"
        if "↑" in directions and "↓" in directions:
            replacement = "|"
        if "↑" in directions and "→" in directions:
            replacement = "L"
        if "←" in directions and "↑" in directions:
            replacement = "J"
        if "←" in directions and "↓" in directions:
            replacement = "7"
        if "→" in directions and "↓" in directions:
            replacement = "F"

    return replacement
        
        
def get_cost(array2D):
    costs = { 
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        ".": 0,
        "#": 0
    }
    
    
    total_cost = 0
    for iy, row in enumerate(array2D):
        for ix, tile in enumerate(row):
            basic_cost = costs[tile]
            factor = 1 + (iy) + (ix*1000)
            cost = basic_cost * factor
            total_cost += cost
    return total_cost

def is_compatibile(current, next, direction, array2D):
    next = array2D[next.y][next.x]
    if next == "." or current == ".": return True
    current = array2D[current.y][current.x]
    return next in connections[current][direction]

def possiblePaths(array2D):
    queue = Queue()
    start = Vec2D(0,0)
    queue.put((start + Vec2D(0,1), [start, Vec2D(0,1)]))
    
    successfullPaths = []
    oob = lambda p, x: p.x < 0 or p.y < 0 or p.y > len(x)-1 or p.x > len(x[0])-1        
    count = sum(item != "#" for row in array2D for item in row)
    
    while not queue.empty():
        node, path = queue.get()
        tile = array2D[node.y][node.x]
        for d, v in steps.items():
            if d not in connections[tile].keys():
                continue
            next_node = node + Vec2D(*v)
            if oob(next_node, array2D):
                continue
            if not is_compatibile(node, next_node, d, array2D):
                continue
            next_tile = array2D[next_node.y][next_node.x]
            if next_node == start and len(path) >= count:
                successfullPaths.append(path)
                return path
            if next_node not in path and next_tile != "#":
                queue.put((next_node, path + [next_node]))
    return successfullPaths
        
def pt2(array2D):
    paths = possiblePaths(array2D)
    pass
            
def pt1(array2D):
    found_replacement = True
    while found_replacement:
        found_replacement = False
        for iy, row in enumerate(array2D):
            for ix, tile in enumerate(row):
                if tile == "#":
                    continue
                replacement = deduce_point(Vec2D(ix, iy), array2D)
                if replacement != tile and replacement is not None:
                    array2D[iy][ix] = replacement
                    found_replacement = True
    cost = get_cost(array2D)
    print(cost)

def main(input_file):
    array2D = []
    for idx, row in enumerate(input_file.read().splitlines()):
        array2D.append([])
        for value in row:
                array2D[idx].append(value)
    input_file.close()
    # print2D(array2D)
    pt1(array2D)
    print2D(array2D)
    pt2(array2D)


                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))