#!/usr/bin/env python3
from collections import deque

COLORS = 'roygbv'
NUM_COLORS = len(COLORS)
BAD = 255
LOOKUP = [BAD] * 256
for i, c in enumerate(COLORS):
    LOOKUP[ord(c)] = i

def load(file: str) -> list[int]:
    with open(file) as f:
        program = compile(f.read().strip())

    assert(BAD not in program)
    return program

def compile(source: str):
    return [LOOKUP[ord(c)] for c in source]

def part1(program: list[int]) -> int:
    '''
    >>> part1(compile('obbvb'))
    16
    >>> part1(compile('roygbv'))
    11
    >>> part1(compile('vbgyor'))
    30
    >>> part1(compile('vvvvvv'))
    35
    '''
    last = 0
    wraps = 0

    for instruction in program:
        if instruction <= last:
            wraps += 1

        last = instruction

    return (wraps * 6) + last

def part2(program: list[int]) -> int:
    '''
    >>> part2(compile('rybryb'))
    32
    >>> part2(compile('vrvbvg'))
    33
    >>> part2(compile('groovyyoyo'))
    55
    >>> part2(compile('roygbvroygbvroygbv'))
    103
    '''
    last = 0
    wraps = program.count(0)

    optimized = deque(sorted([i for i in program if i != 0]))

    if not optimized:
        return wraps * NUM_COLORS

    while optimized:
        last = optimized.pop()
        wraps += 1

    return (wraps * NUM_COLORS) + last - NUM_COLORS

def main() -> None:
    program = load('input1.txt')
    value = part1(program)
    print(f'Part 1: {value}')

    value = part2(program)
    print(f'Part 2: {value}')

if __name__ == '__main__':
    main()
