#!/usr/bin/env python3


def deliver_package(route: str) -> int:
    pos = [0, 0]
    visited = {(0, 0)}
    moves = {">": (1, 0), "<": (-1, 0), "^": (0, 1), "v": (0, -1)}
    for char in route:
        dx, dy = moves[char]
        pos[0] += dx
        pos[1] += dy
        visited.add(tuple(pos))
    return len(visited)


def deliver_packages_with_robo(route: str) -> int:
    santa_pos = [0, 0]
    robo_pos = [0, 0]
    visited = {(0, 0)}
    moves = {">": (1, 0), "<": (-1, 0), "^": (0, 1), "v": (0, -1)}
    for index, char in enumerate(route):
        dx, dy = moves[char]
        if index % 2 == 0:
            santa_pos[0] += dx
            santa_pos[1] += dy
            visited.add(tuple(santa_pos))
        else:
            robo_pos[0] += dx
            robo_pos[1] += dy
            visited.add(tuple(robo_pos))
    return len(visited)


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        data = f.read().strip()
    print(f"Santa deliver alone: {deliver_package(data)}")
    print(f"Santa and Robo-Santa: {deliver_packages_with_robo(data)}")

    # Visalization, uncomment if desired
    # from visualize import plot_route, visualize_route, visualize_route_animated

    # plot_route(data)
    # visualize_route(data)
    # visualize_route_animated(data, delay=0.1)
