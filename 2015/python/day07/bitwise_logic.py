#!/usr/bin/env python3


def parse_lines(lines: list[str]) -> dict[str, list[str]]:
    instructions = {}
    for line in lines:
        parts = line.split(" -> ")
        instructions[parts[-1].strip()] = list(parts[0].split(" "))
    return instructions


def perform_operation(operation: str, operands: list[int]) -> int:
    if operation == "AND":
        return operands[0] & operands[1]
    elif operation == "OR":
        return operands[0] | operands[1]
    elif operation == "LSHIFT":
        return operands[0] << operands[1]
    elif operation == "RSHIFT":
        return operands[0] >> operands[1]
    elif operation == "NOT":
        return ~operands[0] & 0xFFFF
    else:
        raise ValueError(f"Unknown operation: {operation}")


def resolve_or_int(
    token: str, instructions: dict[str, list[str]], signals: dict[str, int]
) -> int:
    return int(token) if token.isdigit() else resolve(token, instructions, signals)


def resolve(
    wire: str, instructions: dict[str, list[str]], signals: dict[str, int]
) -> int:
    if wire in signals:
        return signals[wire]
    wire_value = instructions[wire]
    if len(wire_value) == 1:
        value = resolve_or_int(wire_value[0], instructions, signals)
    elif len(wire_value) == 2:
        value = perform_operation(
            wire_value[0], [resolve_or_int(wire_value[1], instructions, signals)]
        )
    elif len(wire_value) == 3:
        operation = wire_value[1]
        left = resolve_or_int(wire_value[0], instructions, signals)
        right = resolve_or_int(wire_value[2], instructions, signals)
        value = perform_operation(operation, [left, right])
    else:
        raise ValueError(f"Invalid instructions for wire {wire}: {wire_value}")

    signals[wire] = value
    return value


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        data = f.readlines()
    lines = parse_lines(data)
    wire_a_original = resolve("a", lines, {})
    print(f"Wire 'a' signal original: {wire_a_original}\n")
    print(f"Wire 'a' after rewrite: {resolve('a', lines, {'b': wire_a_original})}")
