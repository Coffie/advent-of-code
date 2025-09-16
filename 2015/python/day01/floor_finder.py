#!/usr/bin/env python3


def read_file(file_name: str) -> str:
    with open(file_name) as f:
        return f.read()


def floor_counter(data: str, floor: int = 0) -> int:
    return floor + data.count("(") - data.count(")")


def basement_finder(data: str, floor: int = 0) -> int:
    for index, char in enumerate(data):
        if char == "(":
            floor += 1
        elif char == ")":
            floor -= 1
            if floor < 0:
                return index + 1
    return -1  # Return -1 if basement is never reached


if __name__ == "__main__":
    data = read_file("input.txt")
    print(f"Floor number: {floor_counter(data)}")
    print(f"First time entering basement: {basement_finder(data)}")
