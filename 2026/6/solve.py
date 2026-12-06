#!/usr/bin/python3
"""AOC 6th day."""
import sys
from collections import defaultdict
from queue import Queue 

class Vec2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vec2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vec2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vec2D(self.x * scalar, self.y * scalar)

    def cross(self, other):
        """2D cross product (determinant of 2x2 matrix)."""
        return self.x * other.y - self.y * other.x

    def __repr__(self):
        return f"({int(self.x)}, {int(self.y)})"

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v):
        self.graph[u].append(v)
        
    def get_corners(self) -> list:
        """Nodes connected to two neighbors."""
        return [u for u, nbrs in self.graph.items() if len(nbrs) == 2]

                    
    def BFS(self, start) -> dict:
        """Returns {node: shortest_distance} from start to all reachable nodes in O(N)."""
        distances = {start: 0}
        queue = Queue()
        queue.put(start)

        while not queue.empty():
            s = queue.get()
            d = distances[s] + 1
            for nxt in self.graph[s]:
                if nxt not in distances:
                    distances[nxt] = d
                    queue.put(nxt)
        return distances
    
    def _walk_to_adjacent_corner(self, start_corner):
        """Walks along one border edge from start_corner to the next corner, returning (corner, distance)."""
        prev, curr = start_corner, self.graph[start_corner][0]
        steps = 1
        while len(self.graph[curr]) != 2:
            nxt = next(w for w in self.graph[curr] if w != prev and len(self.graph[w]) <= 3)
            prev, curr = curr, nxt
            steps += 1
        return curr, steps

    def build_grid_coords(self) -> dict:
        """Constructs {node: Vec2D with (0, 0) origin."""
        c00 = self.get_corners()[0]
        c0C, cols_minus_1 = self._walk_to_adjacent_corner(c00)

        dist_00 = self.BFS(c00)
        dist_0C = self.BFS(c0C)

        rc_map = {}
        for node in self.graph:
            d00 = dist_00[node]
            d0C = dist_0C[node]
            y = (d00 + d0C - cols_minus_1) // 2  # row -> Cartesian y
            x = d00 - y                          # col -> Cartesian x
            rc_map[node] = Vec2D(x, y)

        return rc_map


def get_middle(g: Graph):
    corners = g.get_corners()
    # compute distances from each of the 4 corners
    corner_dists = [g.BFS(corner) for corner in corners]

    for light in g.graph:
        distances = [dist_map[light] for dist_map in corner_dists]
        if len(set(distances)) == 1: # distances to the light are equal
            return light
        
def transform(grid_coords, known_coords: dict):
    # wX - position in target "world" coordinates
    # gX - position in grid coordinates relative to (0, 0)
    (k0, w0), (k1, w1), (k2, w2) = list(known_coords.items())
    g0, g1, g2 = grid_coords[k0], grid_coords[k1], grid_coords[k2]

    dg1, dg2 = g1 - g0, g2 - g0
    dw1, dw2 = w1 - w0, w2 - w0

    det = dg1.cross(dg2)

    # Basis vectors for +1 step along axis
    step_x = (dw1 * dg2.y - dw2 * dg1.y) * (1 / det)
    step_y = (dw2 * dg1.x - dw1 * dg2.x) * (1 / det)

    # World coordinate of grid (0, 0)
    origin = w0 - (step_x * g0.x + step_y * g0.y)

    return {
        node: origin + step_x * vec.x + step_y * vec.y
        for node, vec in grid_coords.items()
    }



def main(input_file, is_test):
    light_connections_map = defaultdict(set)
    for line in input_file:
        light, connections = line.rstrip().split("-")
        for other_light in connections.split(","):
            light_connections_map[light].add(other_light)
            light_connections_map[other_light].add(light)
            
    g = Graph()
    for u, neighbors in light_connections_map.items():
        for v in neighbors:
            g.add_edge(u, v)
    
    known_coords = {
        '1': Vec2D(47, 30),
        '2': Vec2D(29, 59),
        '3': Vec2D(56, 35),
    } if not is_test else {
        '1': Vec2D(11, 20),
        '2': Vec2D(10,22),
        '3': Vec2D(12,20),
    }
    
    calculated_coords = transform(g.build_grid_coords(), known_coords)
    print("middle:", get_middle(g))
    print("node of interest:", calculated_coords['2026' if not is_test else '7'])
    
                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'), env_test_run)