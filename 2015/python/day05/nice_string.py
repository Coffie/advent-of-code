#!/usr/bin/env python3

VOWELS = "aeiou"
BAD_PAIRS = ("ab", "cd", "pq", "xy")


def string_is_nice(s: str) -> bool:
    vowels = sum(char in VOWELS for char in s)
    has_double = any(a == b for a, b in zip(s, s[1:]))
    has_bad = any(a + b in BAD_PAIRS for a, b in zip(s, s[1:]))
    return vowels >= 3 and has_double and not has_bad


def string_is_nice_new(s: str) -> bool:
    pairs = {}
    has_pair = False
    for i in range(len(s) - 1):
        pair = s[i : i + 2]
        if pair in pairs and i - pairs[pair] > 1:
            has_pair = True
            break
        pairs[pair] = i
    has_pair = any(s.count(a + b) >= 2 for a, b in zip(s, s[1:]))
    has_repeat = any(a == c for a, c in zip(s, s[2:]))
    return has_pair and has_repeat


def nice_string_counter(strings: str) -> int:
    return sum(string_is_nice(line) for line in strings.splitlines())


def nice_string_counter_new(strings: str) -> int:
    return sum(string_is_nice_new(line) for line in strings.splitlines())


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        data = f.read()
    print(f"Nice strings: {nice_string_counter(data)}")
    # print(f"Nice strings new: {nice_string_counter_new(data)}")
    a = nice_string_counter_new(data)
