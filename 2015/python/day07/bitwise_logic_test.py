#!/usr/bin/env python3

import pytest

from bitwise_logic import parse_lines, perform_operation, resolve

TEST_CASE = [
    "123 -> x",
    "456 -> y",
    "x AND y -> d",
    "x OR y -> e",
    "x LSHIFT 2 -> f",
    "y RSHIFT 2 -> g",
    "NOT x -> h",
    "NOT y -> i",
]


def test_resolve():
    instructions = parse_lines(TEST_CASE)
    assert resolve("d", instructions, {}) == 72
    assert resolve("e", instructions, {}) == 507
    assert resolve("f", instructions, {}) == 492
    assert resolve("g", instructions, {}) == 114
    assert resolve("h", instructions, {}) == 65412
    assert resolve("i", instructions, {}) == 65079
    assert resolve("x", instructions, {}) == 123
    assert resolve("y", instructions, {}) == 456


def test_parse_lines():
    a = parse_lines(TEST_CASE)
    assert len(a) == 8
    assert type(a) is dict
    assert a["x"] == ["123"]


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        ("AND", ["123", "456"], 72),
        ("OR", ["123", "456"], 507),
        ("LSHIFT", ["123", "2"], 492),
        ("RSHIFT", ["456", "2"], 114),
        ("NOT", ["123"], 65412),  # Assuming 16-bit unsigned integer
    ],
)
def test_perform_operation(operation: str, operands: list[str, str], expected: int):
    assert perform_operation(operation, operands) == expected
