#!/usr/bin/python3
"""AOC 11th day."""

import sys
from operator import mul, add, sub
from functools import reduce
from itertools import product
from collections import defaultdict

class Indexed:
    def __init__(self, index_and_value):
        (self.index, self.value) = index_and_value
            
def applyOperators(input, operators):
    return reduce(lambda acc, next: operators[next.index](acc, next.value), map(Indexed, enumerate(input[1::])), input[0])

def isPossiblyTrue(input, expected, operators):
    operators_combinations = product(operators, repeat=len(input)-1)
    for operators in operators_combinations:
        if applyOperators(input, operators) == expected: return True
    return False

def concat(a, b):
    return int(f"{a}{b}")

def checkCondition(l, c, r):
    if c == "<":
        return l < r
    if c == ">":
        return l > r
    return False

def intOrValue(i, registers):
    try:
        return int(i)
    except ValueError:
        return registers[i]

def applyOperator(registers, l, o, r,):
    operators = {
        "-": sub,
        "+": add
    }
    oper = operators[o]
    l = intOrValue(l, registers)
    r = intOrValue(r, registers)
    return oper(l, r)

def main(input_file):
    lines =  input_file.read().splitlines()
    
    
    registers = defaultdict(int)
    registers['acc'] = 2026

    for index, line in enumerate(lines):
        registry_name, instruction = line.split(" = ")
        condition = None
        condition_result = None
        if "if" in instruction:
            instruction, condition = instruction.split(" if ")
            c_l, c_o, c_r = condition.split(" ")
        
        l,o,r = instruction.split(" ")
        
        if condition is not None:
            condition_result = checkCondition(registers[c_l], c_o, int(c_r))
            if condition_result:
                registers[registry_name] = applyOperator(registers, l, o, r)
        else:
            registers[registry_name] = applyOperator(registers, l, o, r)

    print(registers['acc'])
    
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))