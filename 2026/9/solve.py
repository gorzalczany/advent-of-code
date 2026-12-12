#!/usr/bin/python3
"""AOC 9th day."""
import sys

# use (row, col) coordinates
steps = {
  "↑": (-1, 0),
  "←": (0, -1),
  "→": (0, 1),
  "↓": (1, 0)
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

def tile_for_directions(directions):
    # return tile if matching directions. Eg L for [↑, →]
    return next(tile for tile, dirs in connections.items()
                if set(dirs) == set(directions))
 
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
    def deduce_point(point, array2D):
        """`point` is a (row, col) tuple; returns deduced symbol, or None if can't be done"""
        H, W = len(array2D), len(array2D[0])
        known_directions = []      # adjacent is a known trace that we can connect to
        possible_directions = []   # adjacent is "."

        for direction, (dr, dc) in steps.items():
            nr, nc = point[0] + dr, point[1] + dc
            if not (0 <= nr < H and 0 <= nc < W):
                continue

            adjacent = array2D[nr][nc]
            if adjacent == ".":
                possible_directions.append(direction)
            elif adjacent in connections["."][direction]:
                known_directions.append(direction)

        if len(known_directions) == 2:
            directions = known_directions
        elif len(known_directions) + len(possible_directions) == 2:
            directions = known_directions + possible_directions
        else:
            return None

        return tile_for_directions(directions)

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

    pt1(array2D) 
    pt2(array2D) #array2D already modified with shapes deduced in pt1


                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))
