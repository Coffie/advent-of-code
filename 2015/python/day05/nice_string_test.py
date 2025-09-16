#!/usr/bin/env python3

import pytest

from nice_string import string_is_nice, string_is_nice_new


@pytest.mark.parametrize(
    "input_string, expected_part1, expected_part2",
    [
        ("", False, False),
        ("ugknbfddgicrmopn", True, False),
        ("aaa", True, False),
        ("xxyxx", False, True),
        ("qjhvhtzxzqqjkmpb", False, True),
        ("uurcxstgmygtbstg", False, False),
        ("ieodomkazucvgmuy", False, False),
    ],
    ids=[
        "empty",
        "part1-example",
        "part1-vowel-double",
        "part2-repeats",
        "part2-nice",
        "part2-fails-1",
        "part2-fails-2",
    ],
)
def test_string_is_nice_both(input_string, expected_part1, expected_part2):
    assert string_is_nice(input_string) == expected_part1
    assert string_is_nice_new(input_string) == expected_part2


@pytest.mark.parametrize(
    "input_string, expected",
    [
        ("", False),
        ("ugknbfddgicrmopn", True),
        ("aaa", True),
        ("jchzalrnumimnmhp", False),
        ("haegwjzuvuyypxyu", False),
        ("dvszwmarrgswjxmb", False),
        ("aei", False),
        ("aeiouaeiouaeiou", False),
        ("abcdde", False),
        ("aabbccdd", False),
        ("xxyxx", False),
        ("aeibb", True),
    ],
)
def test_string_is_nice(input_string: str, expected: bool):
    assert string_is_nice(input_string) == expected


@pytest.mark.parametrize(
    "input_string, expected",
    [
        ("", False),
        ("qjhvhtzxzqqjkmpb", True),
        ("xxyxx", True),
        ("uurcxstgmygtbstg", False),
        ("ieodomkazucvgmuy", False),
        ("aaa", False),
    ],
)
def test_string_is_nice_new(input_string: str, expected: bool):
    assert string_is_nice_new(input_string) == expected
