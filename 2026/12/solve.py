#!/usr/bin/python3
"""AOC 12th day."""
import sys
from functools import cached_property
from collections import deque, defaultdict
from itertools import combinations
import heapq

class Room:
    """
            N
        W       E
            S
   
        Room is 2D array represented by `#` and `.`
        There is an entry at W and possible connection to any other direction.  
        Nodes are expressed as (row, col)      
    """
    @cached_property
    def openings(self):
        mid = self.size // 2
        last = self.size - 1
        return {
            "N": (0, mid),
            "E": (mid, last),
            "S": (last, mid),
            "W": (mid, 0),
        }
        
    @cached_property
    def steps_between_openings(self):    
        steps = {}
        for source in self.openings:
            distances = self.BFS(source)
            steps[source] = {
                target: distances.get(cell)
                for target, cell in self.openings.items()
            }
        return steps
        
    def __init__(self, name, recursive, mundane):
        self.name = name
        self.recursive = recursive
        self.mundane = mundane
        self.size = len(mundane)
    
    
    def BFS(self, start):
        moves = {
            "N": (-1,  0),
            "S": ( 1,  0),
            "W": ( 0, -1),
            "E": ( 0,  1),
        }
        start_cell = self.openings[start]
        distances = {start_cell: 0}
        queue = deque([start_cell])

        while queue:
            row, col = queue.popleft()
            next_dist = distances[(row, col)] + 1

            for dr, dc in moves.values():
                nr = row + dr
                nc = col + dc
                cell = (nr, nc)

                if not (0 <= nr < self.size):
                    continue
                if not (0 <= nc < self.size):
                    continue
                if self.mundane[nr][nc] != ".":
                    continue
                if cell in distances:
                    continue

                distances[cell] = next_dist
                queue.append(cell)

        return distances

def dijkstra(graph, start):
    distances = {start: 0}
    pq = [(0, start)]

    while pq:
        d, u = heapq.heappop(pq)
        if d != distances[u]:
            continue

        for v, w in graph.get(u, ()):
            nd = d + w
            old = distances.get(v)
            if old is None or nd < old:
                distances[v] = nd
                heapq.heappush(pq, (nd, v))

    return distances    

def domain_expansion(rooms, current_steps):
    next_steps = {}

    for room_name, room in rooms.items():
        graph = defaultdict(list)

        def add_edge(u, v, weight):
            graph[u].append((v, weight))
            graph[v].append((u, weight))

        for row in range(room.size):
            for col in range(room.size):
                sub_room_name = room.recursive[row][col]
                sub_room_costs = current_steps[sub_room_name]

                for entry, exit in combinations(room.openings.keys(), 2):
                    cost = sub_room_costs[entry][exit]
                    if cost is not None:
                        add_edge(
                            ((row, col), entry),
                            ((row, col), exit),
                            cost,
                        )

                # connect to room on the right
                if col + 1 < room.size:
                    add_edge(
                        ((row, col), "E"),
                        ((row, col + 1), "W"),
                        1,
                    )

                # connect to room below
                if row + 1 < room.size:
                    add_edge(
                        ((row, col), "S"),
                        ((row + 1, col), "N"),
                        1,
                    )

        room_next = {}
        for entry_name, entry_node in room.openings.items():
            dist = dijkstra(graph, (entry_node, entry_name))
            room_next[entry_name] = {
                exit_name: dist.get((exit_node, exit_name))
                for exit_name, exit_node in room.openings.items()
            }

        next_steps[room_name] = room_next

    return next_steps


def pt1(raw_rooms):
    rooms = {}
    for name, (recursive, mundane) in raw_rooms.items():
        room = Room(name, recursive, mundane)
        rooms[name] = room
    
    # summaries for all rooms
    current_steps = {
        room.name: room.steps_between_openings
        for room in rooms.values()
    }
    
    # deployment of T room
    current_steps = domain_expansion(rooms, current_steps)
    
    # 8 times the expansion
    for _ in range(8):
        current_steps = domain_expansion(rooms, current_steps)
    

    print(current_steps["T"]["W"]["E"])


def main(input_file):
    lines =  input_file.read().splitlines()
    
    raw_rooms = []
    for index, line in enumerate(lines):
        if line.startswith('Room'):
            raw_rooms.append([line])
        else:
            raw_rooms[-1].append(line)

    rooms = {}
    for raw_room in raw_rooms:
        properties = "\n".join(raw_room).strip().split("\n\n")
        
        name = properties[0].split('"')[1]
        
        recursive = properties[1].splitlines()
        mundane = properties[2].splitlines()
        
        rooms[name] = (recursive, mundane)
            
    pt1(rooms)
    
    
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))







    
### Bonus... naive me started here:
def recursive_expansion(workshop, rooms):
    expanded_workshop = []
    
    for row in workshop:
        new_rooms = [rooms[room_name][0] for room_name in row]
        for room_rows in zip(*new_rooms):
            combined_row = [cell for sub_row in room_rows for cell in sub_row]
            expanded_workshop.append("".join(combined_row))
            
    return expanded_workshop


def deploy_rooms(rooms, workshop):
    deployed = []
    
    for row in workshop:
        new_rooms = [rooms[room_name][1] for room_name in row]
        for room_rows in zip(*new_rooms):
            combined_row = [cell for sub_row in room_rows for cell in sub_row]
            deployed.append("".join(combined_row))
            
    return deployed


def naive_pt1(rooms):
    workshop = rooms["T"][0]
    
    expand_times = 8
    for i in range(0, expand_times):
        workshop = recursive_expansion(workshop, rooms)
        continue
    
    deployed = deploy_rooms(rooms, workshop)
    pass