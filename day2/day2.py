#!/usr/bin/env python3
COLORS = 'roygbv'
NUM_COLORS = len(COLORS)
LOOKUP = [0] * 256
for _i, _c in enumerate(COLORS):
    LOOKUP[ord(_c)] = _i


def load(file: str) -> list[int]:
    with open(file) as f:
        return compile_program(f.read().strip())


def compile_program(source: str) -> list[int]:
    if bool(set(source) - set(COLORS)):
        raise ValueError('Invalid color(s) present, must be one of r,o,y,g,b,v')
    return [LOOKUP[ord(c)] for c in source]


def distance(program: list[int]) -> int:
    last = 0
    wraps = 0
    for instruction in program:
        if instruction <= last:
            wraps += 1

        last = instruction
    return (wraps * NUM_COLORS) + last


def optimize(program: list[int]) -> list[int]:
    return ([0] * program.count(0)) + sorted((i for i in program if i != 0), reverse=True)


def part1(program: list[int]) -> int:
    '''
    >>> part1(compile_program('obbvb'))
    16
    >>> part1(compile_program('roygbv'))
    11
    >>> part1(compile_program('vbgyor'))
    30
    >>> part1(compile_program('vvvvvv'))
    35
    '''
    return distance(program)


def part2(program: list[int]) -> int:
    '''
    >>> part2(compile_program('rybryb'))
    32
    >>> part2(compile_program('vrvbvg'))
    33
    >>> part2(compile_program('groovyyoyo'))
    55
    >>> part2(compile_program('roygbvroygbvroygbv'))
    103
    '''
    return distance(optimize(program))


def main() -> None:
    program = load('input1.txt')
    value = part1(program)
    print(f'Part 1: {value}')

    value = part2(program)
    print(f'Part 2: {value}')

if __name__ == '__main__':
    main()
