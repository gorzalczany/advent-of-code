#!/usr/bin/python3
"""AOC 11th day."""

import sys
from operator import add, sub, lt, gt
from collections import defaultdict
import math

class InclusiveRange:

    def __init__(self, start, end):
        self._start = start
        self._end = end

    @property
    def start(self):
        return self._start

    @property
    def end(self):
        return self._end

    def is_empty(self) -> bool:
        return self._start > self._end

    def count(self) -> int:
        return 0 if self.is_empty() else (self._end - self._start) + 1

    def __and__(self, other: "InclusiveRange") -> "InclusiveRange":
        return InclusiveRange(
            max(self._start, other._start), min(self._end, other._end)
        )

    def __contains__(self, item: int) -> bool:
        return self._start <= item <= self._end

    def __iter__(self):
        return iter(range(int(self._start), int(self._end) + 1))

    def __repr__(self) -> str:
        return f"InclusiveRange({self.start}, {self.end})"

    def __str__(self) -> str:
        return "[]" if self.is_empty() else f"[{self.start}, {self.end}]"

    def is_intersecting(self, other):
        return not (self.end + 1 < other.start or other.end + 1 < self.start)
    
    def merge(self, other):
        if self.end + 1 >= other.start:
            self._end = max(self.end, other.end)
            return None
        return other


def mergedOverlappingRanges(ranges: list[InclusiveRange]) -> list[InclusiveRange]:
    if not ranges:
        return []

    ranges.sort(key=lambda r: r.start)
    merged = [ranges[0]]

    for current in ranges[1:]:
        last = merged[-1]
        remaining = last.merge(current)
        if remaining:
            merged.append(remaining)

    return merged

def intOrValue(i, registers):
    try:
        return int(i)
    except ValueError:
        return registers[i]
    
def just_true(a, b):
    return True
    
def applyOperator(registers, l, o, r,):
    operators = {
        "-": sub,
        "+": add,
        "<": lt,
        ">": gt,
        "forced": just_true
    }
    oper = operators[o]
    l = intOrValue(l, registers)
    r = intOrValue(r, registers)
    return oper(l, r)

def pt1(input):
    registers = defaultdict(int)
    registers['acc'] = 2026

    for instruction, condition in input:             
        c_l, c_o, c_r = condition
        l,o,r = instruction
        
        if applyOperator(registers, c_l, c_o, c_r):
            registers["acc"] = applyOperator(registers, l, o, r)
    print(registers['acc'])

def get_delta(instruction):
    """return (sgin, delta) tuple"""
    l, o, p = instruction
    if l == "acc":
        p = int(p)
        return (1, -p if o == "+" else p)
    else:
        l = int(l)
        return  (-1 if o == "-" else 1, l if o == "-" else -l)

def condition_to_ranges(condition) -> tuple[InclusiveRange, InclusiveRange]:
    _, op, r = condition
    if op == "forced":
        return InclusiveRange(-math.inf, math.inf), InclusiveRange(1, 0)
    num = int(r)
    if op == ">":
        return InclusiveRange(num + 1, math.inf), InclusiveRange(-math.inf, num)
    elif op == "<":
        return InclusiveRange(-math.inf, num - 1), InclusiveRange(num, math.inf)
    else: raise ValueError(f"Unknown op: {op}")

def pt2(input):

    input = reversed(input)
    desired = 2026
    candidates = [InclusiveRange(desired, desired)]
    
    for i, (instruction, condition) in enumerate(input):
        print(i, len(candidates))
        tmp_candidates = []
        for candidate in candidates:
            passing, failing = condition_to_ranges(condition)
            
            failing_branch = candidate & failing
            true_branch = []
            
            sign, delta = get_delta(instruction)
            if sign == 1:
                prev_range = InclusiveRange(candidate.start + delta, candidate.end + delta)
                true_branch = prev_range & passing
            elif sign == -1:
                prev_range = InclusiveRange(delta - candidate.end, delta - candidate.start)
                true_branch = prev_range & passing
            
            if not true_branch.is_empty():
                tmp_candidates.append(true_branch)
            if not failing_branch.is_empty():
                tmp_candidates.append(failing_branch)
        
        candidates = mergedOverlappingRanges(tmp_candidates)
    
    print(sum(c.count() for c in candidates))

        
def parseInput(lines):
    output = []
    for index, line in enumerate(lines):
        registry_name, instruction = line.split(" = ")
        if "if" in instruction:
            instruction, condition = instruction.split(" if ")
            # c_l, c_o, c_r = condition.split(" ")
        else:
            condition = None
            
        l,o,r = instruction.split(" ")
        output.append(((l,o,r),((condition or "1 forced 1").split())))
    return output

def main(input_file):
    lines =  input_file.read().splitlines()
    input = parseInput(lines)
    pt1(input)
    pt2(input)
    
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))