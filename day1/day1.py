#!/usr/bin/env python3
from collections import defaultdict
from itertools import islice
from math import prod

def load(file: str):
    with open(file) as f:
        values = [int(line.strip()) for line in f]
    return values

def first_three_product(values: list[int], highest: bool):
    frequencies: dict[int, int] = defaultdict(int)

    for value in values:
        frequencies[value] += 1

    sorted_frequencies = dict(sorted(frequencies.items(), key = lambda i: i[1], reverse = highest))

    first_three = islice(sorted_frequencies.keys(), 3)

    return prod(first_three)

def part1(values: list[int]):
    '''
    >>> part1(load('test1.txt'))
    186276
    '''
    return first_three_product(values, True)

def part2(values: list[int]):
    '''
    >>> part2(load('test1.txt'))
    193050
    '''
    return first_three_product(values, False)

def main():
    values = load('input1.txt')
    value = part1(values)
    print(f'Part 1: {value}')

    value = part2(values)
    print(f'Part 2: {value}')

if __name__ == '__main__':
    main()
