#!/usr/bin/python3
"""AOC 11th day."""

import sys
from operator import add, sub, lt, gt
from collections import defaultdict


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



def reverse_instruction(instruction, val):
  l, o, r = instruction

  if l == "acc":
    num = int(r)
    return val - num if o == "+" else val + num
  else:
    num = int(l)
    return val - num if o == "+" else num - val

def pt2(input):

    input = reversed(input)
    desired = 2026
    candidates = [desired]
    
    for instruction, condition in input: 
        c_l, c_o, c_r = condition

        tmp_candidates = set()
        for candidate in candidates:
            if not applyOperator(None, candidate, c_o, c_r):
                tmp_candidates.add(candidate)
        
            prev_val = reverse_instruction(instruction, candidate)
            if applyOperator(None, prev_val, c_o, c_r):
                tmp_candidates.add(prev_val)
        
        candidates = tmp_candidates
    
    print(len(candidates))
        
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