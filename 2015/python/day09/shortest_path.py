#!/usr/bin/env python3

from collections import defaultdict


def build_graph(lines: list[str]):  # graph: dict[str, dict[str, int]]):
    nested = defaultdict(dict)
    for line in lines:
        parts = line.split(" = ")
        distance = int(parts[-1])
        cities = parts[0].split(" to ")
        nested[cities[0]][cities[1]] = distance
        nested[cities[1]][cities[0]] = distance
    print(nested)


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        lines = f.read().splitlines()
    build_graph(lines)
