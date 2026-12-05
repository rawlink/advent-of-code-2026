#!/usr/bin/env python3
from typing import Iterable

def load(file: str) -> list[int]:
    with open(file) as f:
        return list(translate_map(f))


def translate_map(rows: Iterable[str]) -> list[int]:
    table = str.maketrans('.#', '01')
    return [int(row.strip().translate(table), 2) for row in rows]


def count_squares(top: int, bottom: int, length: int) -> int:
    both = top & bottom
    return (both & (both >> length)).bit_count()


def part1(plots: list[int]) -> int:
    '''
    >>> part1(translate_map(['#.###', '.##.#', '##.##', '.#.#.', '.##.#']))
    1
    >>> part1(translate_map(['.##..', '.##.#', '.....', '#.##.', '..##.']))
    2
    >>> part1(translate_map(['#.#.#', '.....', '#.#.#', '.....', '#.#.#']))
    5
    >>> part1(translate_map(['#####', '#####', '#####', '#####', '#####']))
    30
    '''
    count = 0
    height = len(plots)
    # ranges/indexes are marginally faster (~9%) than iteration/slices for larger maps
    for top_row_num, top_row in enumerate(plots):
        top_row = plots[top_row_num]
        for bottom_row_num in range(top_row_num + 1, height):
            count += count_squares(top_row, plots[bottom_row_num], bottom_row_num - top_row_num)
    return count


def part2(plots: list[int]) -> int:
    '''
    >>> part2(list(list()))
    0
    '''
    return 0


def main() -> None:
    plots = load('input1.txt')
    value = part1(plots)
    print(f'Part 1: {value}')
    value = part2(plots)
    print(f'Part 2: {value}')


if __name__ == '__main__':
    main()
