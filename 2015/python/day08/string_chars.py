#!/usr/bin/env python3


def get_code_chars(s: str) -> int:
    return len(s)


def get_memory_chars(s: str) -> int:
    if s.startswith('"') and s.endswith('"'):
        s = s[1:-1]
    decoded = bytes(s, "utf-8").decode("unicode_escape")
    return len(decoded)


def calculate_difference(strings: list[str]) -> tuple[int, int, int]:
    code_total = sum(len(s) for s in strings)
    memory_total = sum(get_memory_chars(s) for s in strings)
    return (code_total, memory_total, code_total - memory_total)


def calculate_encoded_difference(strings: list[str]) -> tuple[int, int]:
    code_total = sum(len(s) for s in strings)
    encoded_total = sum(len(encode_string(s)) for s in strings)
    return (encoded_total, encoded_total - code_total)


def encode_string(s: str):
    s = s.replace("\\", "\\\\").replace('"', '\\"')
    s = f'"{s}"'
    return s


def encode_string_with_cond(s: str):
    new_s = '"'
    for char in s:
        if char == '"':
            new_s += '\\"'
        elif char == "\\":
            new_s += "\\\\"
        else:
            new_s += char
    new_s += '"'
    return new_s


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        data = f.read().splitlines()
    code, memory, diff = calculate_difference(data)
    print(f"String code chars: {code}")
    print(f"Memory chars: {memory}")
    print(f"Result: {diff}")
    encoded, encoded_diff = calculate_encoded_difference(data)
    print(f"Encoded string chars: {encoded}")
    print(f"Encoded difference: {encoded_diff}")
