#!/usr/bin/env python3

import os
import time

import matplotlib.pyplot as plt


def visualize_route(route: str) -> None:
    x, y = 0, 0
    path = [(x, y)]
    moves = {">": (1, 0), "<": (-1, 0), "^": (0, 1), "v": (0, -1)}
    for char in route:
        dx, dy = moves[char]
        x, y = x + dx, y + dy
        path.append((x, y))

    xs, ys = zip(*path)
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)

    width = max_x - min_x + 1
    height = max_y - min_y + 1
    grid = [["." for _ in range(width)] for _ in range(height)]

    for px, py in path:
        grid[max_y - py][px - min_x] = "#"

    grid[max_y - 0][0 - min_x] = "S"
    ex, ey = path[-1]
    grid[max_y - ey][ex - min_x] = "E"

    for row in grid:
        print("".join(row))


def visualize_route_animated(route: str, delay: float = 0.1) -> None:
    x, y = 0, 0
    path = [(x, y)]
    moves = {">": (1, 0), "<": (-1, 0), "^": (0, 1), "v": (0, -1)}

    for char in route:
        dx, dy = moves[char]
        x, y = x + dx, y + dy
        path.append((x, y))

        # Find bounds
        xs, ys = zip(*path)
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)

        width = max_x - min_x + 1
        height = max_y - min_y + 1
        grid = [["." for _ in range(width)] for _ in range(height)]

        for px, py in path:
            grid[max_y - py][px - min_x] = "#"

        grid[max_y - 0][0 - min_x] = "S"  # Start
        grid[max_y - y][x - min_x] = "@"  # Current position

        # Clear screen (works on Linux/Mac/Windows)
        os.system("cls" if os.name == "nt" else "clear")

        # Print frame
        for row in grid:
            print("".join(row))

        time.sleep(delay)


def plot_route(route: str) -> None:
    x, y = 0, 0
    xs, ys = [x], [y]

    moves = {">": (1, 0), "<": (-1, 0), "^": (0, 1), "v": (0, -1)}
    for char in route:
        dx, dy = moves[char]
        x, y = x + dx, y + dy
        xs.append(x)
        ys.append(y)

    plt.plot(xs, ys, "-o")
    plt.scatter([xs[0]], [ys[0]], c="green", label="Start")
    plt.scatter([xs[-1]], [ys[-1]], c="red", label="End")
    plt.legend()
    plt.gca().set_aspect("equal", adjustable="box")
    plt.show()
