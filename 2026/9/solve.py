#!/usr/bin/python3
"""AOC 9th day."""
import sys
from queue import Queue

# use (row, col) coordinates
steps = {
  "↑": (-1, 0),
  "←": (0, -1),
  "→": (0, 1),
  "↓": (1, 0)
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
      pass (row, col) tuple and tile symbol
  """
  availableDirections = connections[origin_tile]
  nextPoints = []
  for direction in availableDirections.keys():
      step = steps[direction]
      nextPoint = (origin_coord[0] + step[0],  origin_coord[1] + step[1])
      nextPoints.append(nextPoint)
  return nextPoints

def deduce_point(point, array2D):
    open_directions = {
        "↑": ["|", "7", "F", "."],
        "←": ["-", "L", "F", "."],
        "→": ["-", "J", "7", "."], 
        "↓": ["|", "L", "J", "."]
    }
    aplicableSteps = []
    for direction, step in steps.items():
        try:
            nr, nc = point[0] + step[0], point[1] + step[1]
            if nr < 0 or nc < 0:
                continue
            toCheck = array2D[nr][nc]
            if toCheck in open_directions[direction]:
                aplicableSteps.append(((direction, step), toCheck))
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

def pt2(array2D):
    pass
            
def pt1(array2D):
    found_replacement = True
    while found_replacement:
        found_replacement = False
        for iy, row in enumerate(array2D):
            for ix, tile in enumerate(row):
                if tile == "#":
                    continue
                replacement = deduce_point((iy, ix), array2D)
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
