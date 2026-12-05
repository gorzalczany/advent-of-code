#!/usr/bin/python3
"""AOC 5th day."""

import sys


def replace(input: str, a: str, b: str) -> str:
    return input.replace(a, b)


def floor_div(a:str, b:str) -> str:
    return str(int(a)//int(b))


def bksp(a: str) -> str:
    if len(a) <= 1:
        return str(0)
    else:
        return a[:-1]


def octal(a: str) -> str:
    return str(oct(int(a))[2:])


def strip_brackets(a: str) -> str:
    return a.strip('[').strip(']')


def press_the_button(display: str, button:str) -> str:
    value = display
    if button.isdigit():
        tmp = value + button   
    elif "*" in button:
        tmp = str(int(value) * int(button.strip('*')))
    elif "/" in button:
        tmp = floor_div(value, button.strip('/'))
    elif "->" in button:
        a, b = button.split("->")
        tmp = replace(value, a, b)
    elif "oct" in button:
        tmp = octal(value)
    elif button == "bksp":
        tmp = bksp(value)
    if len(tmp) <= 4:
        value = tmp
    return value


def sequences_with_one_more_press(sequence: list, buttons: list) -> list:
    sequences = []
    for button in buttons:
        sequences.append(sequence + [button])
    return sequences


def sequence_result(sequence: list):
    display = '0'
    for button in sequence:
        display = press_the_button(display, button)
    return int(display)
    

def main(input_file):    
    buttons = input_file.read().split(" ")
    buttons = list(map(strip_brackets,buttons))
    
    sequences = []
    for button in buttons:
        sequences.append([button])
        
    numbers_pt1 = set()
    numbers_pt2 = set()
    for sequence in sequences:
        new_sequences = sequences_with_one_more_press(sequence, buttons)
        old_val = sequence_result(sequence)
        for sequence in new_sequences:
            new_val = sequence_result(sequence)
            if new_val != old_val and new_val != 0 and new_val not in numbers_pt2:
                sequences.append(sequence)
                numbers_pt2.add(new_val)
                if len(sequence) <= 3:
                    numbers_pt1.add(new_val)
    print(sum(numbers_pt1))
    print(sum(numbers_pt2))
    
    
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))