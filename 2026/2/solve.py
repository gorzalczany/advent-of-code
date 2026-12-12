"""AOC 2nd day."""
from collections import Counter, defaultdict

file = open('1.txt', 'r')
program = file.readline()

pattern = "roygbv"
waypoints = pattern + pattern
program = "rybryb"
total_distance = 0
current_max = 0

patterns = ["roygbv", "oygbvr", "ygbvro", "gbvroy", "bvroyg", "vroygb"]

for pattern in patterns:
    available_moves = Counter(program)
    if available_moves[pattern[0]] == 0:
        continue
    waypoints = pattern + pattern
    for x in program: 
        distances = defaultdict(int)
        
        origin = x
        waypoints_copy = waypoints
        for x in pattern:
            distance = 0
            waypoints = waypoints_copy
            if available_moves[x] == 0:
                continue
            if len(waypoints) <= len(pattern):
                waypoints += pattern 
            if x == waypoints[0]:
                distance += 1
                waypoints = waypoints[1:]
            way, waypoints = waypoints.split(x, 1)
            waypoints = x + waypoints
            distance += len(way)
            distances[x] = distance
        highest = max(distances, key=distances.get)
        waypoints = highest + waypoints
        if highest != origin:
            available_moves[origin] = available_moves[origin]+1
        available_moves[highest] = available_moves[highest]-1
        
        total_distance += distances[highest]
    current_max = max(current_max, total_distance)
print(current_max)

pattern = "roygbv"
waypoints = pattern + pattern
total_distance = 0
for x in program: 
    if len(waypoints) <= len(pattern):
        waypoints += pattern
    distance = 0
    if x == waypoints[0]:
        distance += 1
        waypoints = waypoints[1:]
    way, waypoints = waypoints.split(x, 1)
    waypoints = x + waypoints
    distance += len(way)
    total_distance += distance

print(total_distance)