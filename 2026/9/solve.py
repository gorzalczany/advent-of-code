#!/usr/bin/python3
"""AOC 9th day."""
import sys
from collections import defaultdict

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

def is_compatible(current, nxt, direction, array2D):
    nxt = array2D[nxt[0]][nxt[1]]
    if nxt == ".": return True
    current = array2D[current[0]][current[1]]
    return nxt in connections[current][direction]

def get_adjacency_map(array2D):
    H, W = len(array2D), len(array2D[0])
    adjacency_map = defaultdict(list)
    for iy, row in enumerate(array2D):
        for ix, tile in enumerate(row):
            for d, (dr, dc) in steps.items():
                if d not in connections[tile]:
                    continue
                ny, nx = iy + dr, ix + dc
                if not (0 <= ny < H and 0 <= nx < W):
                    continue
                if not is_compatible((iy, ix), (ny, nx), d, array2D):
                    continue
                adjacency_map[(iy, ix)].append((ny, nx))
    return adjacency_map

def direction_between(a, b):
    """Arrow describing the move from coordinate a to coordinate b."""
    vr, vc = (b[0] - a[0], b[1] - a[1])
    return next(d for d, (dr, dc) in steps.items() if (dr, dc) == (vr, vc))

def deduce_loop(adjacency_map, cells):
    count = len(cells)
    state = {}
    chosen = defaultdict(set)
    rejected = defaultdict(int)
    # union-find over disjoined subpaths
    parent = {v: v for v in cells}
    size = {v: 1 for v in cells}
    # endpoints of subpath represented by root
    ends = {v: (v, v) for v in cells}  
    
    # queue of cells to (re)examine (with dedup)
    pending = set(cells)

    def key(p, q):
        return (p, q) if p < q else (q, p)

    def root_of(cell):
        # path halving
        while parent[cell] != cell:
            parent[cell] = parent[parent[cell]]
            cell = parent[cell]
        return cell

    def far_side(v, root):
        a, b = ends[root]
        assert v == a or v == b
        return b if v == a else a

    def enqueue(v):
        pending.add(v)

    def mark_on(p, q):
        "mark that pair of nodes as a part of a loop"
        if key(p, q) in state:
            assert state[key(p, q)] == True
            return
        state[key(p, q)] = True
        chosen[p].add(q); chosen[q].add(p)
        enqueue(p); enqueue(q)

        rp, rq = root_of(p), root_of(q)
        if rp == rq:
            assert size[rp] == count
            return
        a, b = far_side(p, rp), far_side(q, rq)
        if size[rp] < size[rq]: # union by size
            rp, rq = rq, rp
        parent[rq] = rp
        size[rp] += size[rq]
        ends[rp] = (a, b)
        if size[rp] == count:
            assert b in adjacency_map[a]
            mark_on(a, b)
        elif b in adjacency_map[a] and key(a, b) not in state:
            mark_off(a, b)

    def mark_off(p, q):
        """marks connection between p and q as not a part of the loop"""
        if key(p, q) in state:
            assert state[key(p, q)] != True
            return
        state[key(p, q)] = False
        rejected[p] += 1; rejected[q] += 1
        enqueue(p); enqueue(q)

    # mark already determined tiles as a part of the loop
    for v, tile in cells.items():
        if tile == ".":
            continue
        for u in adjacency_map.get(v, ()):
            mark_on(v, u)

    while pending:
        v = pending.pop()
        edges = adjacency_map.get(v, ())
        live = len(edges) - rejected[v] # marked ON + undecided
        if len(chosen[v]) > 2 or live < 2:
            return None
        if len(chosen[v]) == 2:
            # already have 2 edges marked as on
            # mark remaining as off
            decide = mark_off
        elif live == 2:
            # only two live edges,
            # mark them as part of loop
            decide = mark_on
        else:
            continue
        for u in edges:
            if key(v, u) not in state:
                decide(v, u)

    assert all(len(chosen[v]) == 2 for v in cells)
    start = next(iter(cells))
    loop, prev, cur = [start], None, start
    while True:
        nxt = next(u for u in chosen[cur] if u != prev)
        if nxt == start:
            break
        loop.append(nxt)
        prev, cur = cur, nxt
    assert len(loop) == count
    return loop

def render_loop(loop, array2D):
    """ 'prints' on the mainboard traces between prev and next based on deduced loop """
    array2D = [list(row) for row in array2D]
    for i, cur in enumerate(loop):
        opens = [direction_between(cur, loop[i - 1]),
                 direction_between(cur, loop[(i + 1) % len(loop)])]
        array2D[cur[0]][cur[1]] = tile_for_directions(opens)
    return array2D

def pt2(array2D):
    adjacency_map = get_adjacency_map(array2D)
    cells = {(iy, ix): tile for iy, row in enumerate(array2D)
             for ix, tile in enumerate(row) if tile != "#"}

    loop = deduce_loop(adjacency_map, cells)

    mainboard = render_loop(loop, array2D)

    print(get_cost(mainboard))
            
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