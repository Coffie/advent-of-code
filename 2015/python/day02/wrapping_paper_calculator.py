#!/usr/bin/env python3
from typing import Iterable


def gift_paper(length: int, width: int, height: int) -> int:
    areas = (length * width, width * height, height * length)
    return sum(areas) * 2 + min(areas)


def ribbon_length(length: int, width: int, height: int) -> int:
    shortest, second_shortest, _ = sorted((length, width, height))
    return 2 * (shortest + second_shortest) + (length * width * height)


def parse_dimensions(line: str) -> tuple[int, ...]:
    return tuple(map(int, line.strip().split("x")))


def total_gift_paper(lines: Iterable[str]) -> int:
    return sum(gift_paper(*parse_dimensions(line)) for line in lines)


def total_ribbon_length(lines: Iterable[str]) -> int:
    return sum(ribbon_length(*parse_dimensions(line)) for line in lines)


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        input_lines = f.readlines()

    print(f"Total wrapping paper: {total_gift_paper(input_lines)}")
    print(f"Total ribbon length: {total_ribbon_length(input_lines)}")
