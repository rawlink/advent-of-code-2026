#!/usr/bin/env python3
from collections import Counter
from math import prod

def load(file: str) -> list[int]:
    with open(file) as f:
        values = [int(line.strip()) for line in f if line.strip()]
    return values

def first_three_product(values: list[int], highest: bool) -> int:
    frequencies: dict[int, int] = Counter(values)

    sorted_frequencies = sorted(frequencies.items(), key=lambda i: i[1], reverse=highest)

    return prod(value for value, _ in sorted_frequencies[:3])

def part1(values: list[int]) -> int:
    '''
    >>> part1(load('test1.txt'))
    186276
    '''
    return first_three_product(values, True)

def part2(values: list[int]) -> int:
    '''
    >>> part2(load('test1.txt'))
    193050
    '''
    return first_three_product(values, False)

def main() -> None:
    values = load('input1.txt')
    value = part1(values)
    print(f'Part 1: {value}')

    value = part2(values)
    print(f'Part 2: {value}')

if __name__ == '__main__':
    main()
