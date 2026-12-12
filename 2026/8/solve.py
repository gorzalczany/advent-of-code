#!/usr/bin/python3
"""AOC 8th day."""
import sys
from math import sqrt

def naive_anticript(seed: str, start: int, length: int) -> str:
    crypted = seed
    step = 1
    while start + length >= len(crypted):
        to_copy = crypted [step-1:(2*step-1)]
        to_copy = to_copy[::-1]
        crypted += to_copy
        step += 1

    return crypted[start-1:start+length-1]


def char_at(seed, i):
    while i >= len(seed):
        m = i - len(seed) # jak daleko poza pierwotny tekst seed wykracza szukany indeks i
        step = (int(sqrt(8*m + 1)) - 1) // 2 + 1 # krok w którym powstał znak o indeksie m
        offset = m - step*(step-1)//2 # step*(step-1)//2 to suma długości wszystkich poprzednich etapów
        i = 2*step - 2 - offset 
    return seed[i]

def anticript(seed: str, start: int, length: int) -> str:
    return ''.join(char_at(seed, i) for i in range(start - 1, start - 1 + length))


def main(input_file):
    lines =  input_file.read().splitlines()
    seed, p_start, p_len = map(lambda x: x.split(": ")[-1],lines)
    p_start, p_len = int(p_start), int(p_len)
    
    p1_1 = naive_anticript(seed, p_start, p_len)
    p1_2 = anticript(seed, p_start, p_len)
    print("p1:", p1_1)
    assert(p1_1 == p1_2)
    print("p2:", anticript(seed, p_start+100000000000000, p_len))
    
                
if __name__ == '__main__':
    env_test_run = sys.argv[-1] == '-t'
    
    main(open('1.txt' if not env_test_run else '0.txt', 'r'))