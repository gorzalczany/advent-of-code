#!/usr/bin/env python3
"""AOC 7th day, part 2"""
import sys
from ortools.linear_solver import pywraplp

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


def parse_constraints(lines):
    cons, pts = [], set()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if "is at" in line:
            what, _, _, vec = line.split(" ")
            cons.append(('at', what, Vec2D(*map(int, vec.split(",")))))
            pts.add(what)
        elif "from" in line:
            what, _, vec, _, from_what = line.split(" ")
            cons.append(('from', what, Vec2D(*map(int, vec.split(","))), from_what))
            pts.update([what, from_what])
        elif "is between" in line:
            what, _, _, other, _, another = line.split(" ")
            cons.append(('between', what, other, another))
            pts.update([what, other, another])
    return cons, sorted(pts)


def solve(constraints, pts, target):
    lb, ub = 0, 100_000
    s = pywraplp.Solver.CreateSolver('CLP')
    px = {p: s.NumVar(lb, ub, f"{p}_x") for p in pts}
    py = {p: s.NumVar(lb, ub, f"{p}_y") for p in pts}

    # X is at 123,456       -> x == (123, 456)
    # Y is -2,+8 from X     -> Y == X + (17, -161)
    # Z is between X and Y  -> 2*Z == X + Y  (midpoint)
    for kind, *rest in constraints:
        if kind == 'at':
            name, vector = rest
            s.Add(px[name] == vector.x)
            s.Add(py[name] == vector.y)
        elif kind == 'from':
            name, vector, start_point = rest
            s.Add(px[name] == px[start_point] + vector.x)
            s.Add(py[name] == py[start_point] + vector.y)
        elif kind == 'between':
            name, a, b = rest
            s.Add(2 * px[name] == px[a] + px[b])
            s.Add(2 * py[name] == py[a] + py[b])

    s.Solve()
    return Vec2D(px[target].solution_value(), py[target].solution_value())


def main(input_file):
    lines = input_file.read().splitlines()
    cons, pts = parse_constraints(lines)
    x = solve(cons, pts, 'X')
    print("X:", x)


if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))
