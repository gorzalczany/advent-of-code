"""AOC 1st day."""
from collections import Counter
import functools
import operator

file = open('1.txt', 'r')
lines = file.readlines()
ids = []

for line_index, line in enumerate(lines):
    value = int(line.strip())
    ids.append(value)

ids_counter = Counter(ids)
n = 3

most = ids_counter.most_common(n)
least = ids_counter.most_common()[:-n-1:-1] 

most_common_ids = list(map(lambda x: x[0], most))
least_common_ids = list(map(lambda x: x[0], least))

print(functools.reduce(operator.mul, most_common_ids)) 
print(functools.reduce(operator.mul, least_common_ids)) 