#!/usr/bin/python3
"""AOC 6th day."""
import sys
import numpy as np
from collections import defaultdict
from queue import Queue 
from skimage.transform import AffineTransform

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
        """Constructs {node: (row, col)} with 0.0 origin."""
        c00 = self.get_corners()[0]
        c0C, cols_minus_1 = self._walk_to_adjacent_corner(c00)

        dist_00 = self.BFS(c00)
        dist_0C = self.BFS(c0C)

        rc_map = {}
        for node in self.graph:
            d00 = dist_00[node]
            d0C = dist_0C[node]
            r = (d00 + d0C - cols_minus_1) // 2
            c = d00 - r
            rc_map[node] = (r, c)

        return rc_map


def get_middle(g: Graph):
    corners = g.get_corners()
    # compute distances from each of the 4 corners
    corner_dists = [g.BFS(corner) for corner in corners]

    for light in g.graph:
        distances = [dist_map[light] for dist_map in corner_dists]
        if len(set(distances)) == 1: # distances to the light are equal
            return light
        
def transform(grid_coords, known_coords):
    keys = list(known_coords.keys())
    src = np.array([grid_coords[k] for k in keys], dtype=float)
    dst = np.array([known_coords[k] for k in keys], dtype=float)

    tform = AffineTransform()
    tform.estimate(src, dst)

    nodes = list(grid_coords.keys())
    all_src = np.array([grid_coords[n] for n in nodes], dtype=float)
    all_dst = np.round(tform(all_src)).astype(int)

    return {
        node: (int(x), int(y))
        for node, (x, y) in zip(nodes, all_dst)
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
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35),
    } if not is_test else {
        '1': (11, 20),
        '2': (10,22),
        '3': (12,20),
    }
    
    calculated_coords = transform(g.build_grid_coords(), known_coords)
    print("middle:", get_middle(g))
    print("node of interest:", calculated_coords['2026' if not is_test else '7'])
    
                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'), env_test_run)