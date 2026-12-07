#!/usr/bin/python3
"""AOC 7th day."""
import sys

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

    def __repr__(self):
        return f"({int(self.x)}, {int(self.y)})"

def vec_between(a: Vec2D, b: Vec2D) -> Vec2D:
    return (a + b) * 0.5

def other_vec(mid, a):
    return mid * 2 - a

def find_point(lines, target):
    known_exac_locations = {}
    while target not in known_exac_locations:
        for line in lines:
            if "is at" in line:
                # A is at 10606,13707
                what, _, _ , vec = line.split(" ")
                known_exac_locations[what] = Vec2D(*list(map(int, vec.split(","))))
                continue
            if "from" in line:
                # B is +17,-161 from A
                what, _, vec, _, from_what = line.split(" ")
                if from_what not in known_exac_locations:
                    continue
                known_exac_locations[what] = known_exac_locations[from_what] + Vec2D(*list(map(int, vec.split(","))))
                continue
            if "is between" in line:
                # Z is between X and Y
                what, _, _, other, _, another = line.split(" ")
                if other not in known_exac_locations or another not in known_exac_locations:
                    continue
                other = known_exac_locations[other]
                another = known_exac_locations[another]
                known_exac_locations[what] = vec_between(other, another)
                continue
    return known_exac_locations[target]


def main(input_file):
    lines =  input_file.read().splitlines()

    #pt1
    target = "SHOVEL"
    print(target, find_point(lines, target))
    
    #pt2
    target = "X"
    print(target, find_point(lines, target))

                        
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))