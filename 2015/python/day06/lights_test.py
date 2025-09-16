#!/usr/bin/env python3

import pytest

from lights import Lights, parse_instruction


def test_brightness_actions():
    b = Lights(1, 1)
    assert b.brightness_actions["on"](0) == 1
    assert b.brightness_actions["on"](1) == 2
    assert b.brightness_actions["off"](0) == 0
    assert b.brightness_actions["off"](4) == 3
    assert b.brightness_actions["off"](-1) == 0
    assert b.brightness_actions["toggle"](0) == 2
    assert b.brightness_actions["toggle"](2) == 4


def test_actions():
    f = Lights(1, 1)
    assert f.actions["on"](1) == 1
    assert f.actions["on"](0) == 1
    assert f.actions["off"](0) == 0
    assert f.actions["off"](1) == 0
    assert f.actions["toggle"](1) == 0
    assert f.actions["toggle"](0) == 1


def test_lights_constructor():
    f = Lights(3, 3)
    assert len(f.board) == 3
    assert len(f.board[0]) == 3


def test_count_lights():
    b = Lights(3, 3)
    assert b.count_lights() == 0
    b.apply_action("on", (0, 0), (2, 2))
    assert b.count_lights() == 9


def test_apply_action():
    b = Lights(3, 3)
    b.apply_action("on", (0, 0), (2, 2))
    assert b.board[0][0] == 1
    assert b.board[2][2] == 1
    b.apply_action("off", (0, 0), (2, 2))
    assert b.board[0][0] == 0
    assert b.board[2][2] == 0
    b.apply_action("toggle", (0, 0), (2, 2))
    assert b.board[0][0] == 1
    assert b.board[2][2] == 1


def test_toggle_twice():
    b = Lights(2, 2)
    b.apply_action("toggle", (0, 0), (1, 1))
    b.apply_action("toggle", (0, 0), (1, 1))
    assert b.count_lights() == 0


@pytest.mark.parametrize(
    "instruction, expected",
    [
        ("turn on 0,0 through 2,2", ("on", (0, 0), (2, 2))),
        ("turn off 0,0 through 2,2", ("off", (0, 0), (2, 2))),
        ("toggle 0,0 through 2,2", ("toggle", (0, 0), (2, 2))),
    ],
)
def test_parse_instruction(instruction: str, expected):
    assert parse_instruction(instruction) == expected
