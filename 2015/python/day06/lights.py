#!/usr/bin/env python3

from collections.abc import Callable


class Lights:
    board: list[list[int]]
    actions: dict[str, Callable[[int], int]]
    brightness_actions: dict[str, Callable[[int], int]]

    def __init__(self, width: int, height: int):
        self.board = [[0 for _ in range(width)] for _ in range(height)]
        self.actions = {
            "on": lambda _: 1,
            "off": lambda _: 0,
            "toggle": lambda v: 1 - v,
        }
        self.brightness_actions = {
            "on": lambda v: v + 1,
            "off": lambda v: max(0, v - 1),
            "toggle": lambda v: v + 2,
        }

    def apply_action(
        self,
        action: str,
        start: tuple[int, int],
        end: tuple[int, int],
        brightness: bool = False,
    ):
        start_x, start_y = start
        end_x, end_y = end
        func = self.brightness_actions[action] if brightness else self.actions[action]
        for y in range(start_y, end_y + 1):
            for x in range(start_x, end_x + 1):
                self.board[y][x] = func(self.board[y][x])

    def count_lights(self) -> int:
        return sum(row.count(1) for row in self.board)

    def calculate_brightness(self) -> int:
        return sum(sum(row) for row in self.board)


def parse_instruction(s: str) -> tuple[str, tuple[int, int], tuple[int, int]]:
    raw_parts = s.split()
    # Structure is always either:
    # - "toggle x,y through x,y"
    # - "turn on x,y through x,y"
    # - "turn off x,y through x,y"
    action = raw_parts[-4]
    x1, y1 = tuple(map(int, raw_parts[-3].split(",")))
    x2, y2 = tuple(map(int, raw_parts[-1].split(",")))
    start, end = (x1, y1), (x2, y2)
    return (action, start, end)


def apply_light_actions(
    actions: list[str], x: int, y: int, brightness: bool = False
) -> int:
    lights = Lights(x, y)
    for action in actions:
        instruction = parse_instruction(action)
        lights.apply_action(instruction[0], instruction[1], instruction[2], brightness)
    return lights.calculate_brightness() if brightness else lights.count_lights()


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        data = f.read().splitlines()
    print(f"Lights on: {apply_light_actions(data, 1000, 1000)}")
    print(f"Total brightness: {apply_light_actions(data, 1000, 1000, True)}")
