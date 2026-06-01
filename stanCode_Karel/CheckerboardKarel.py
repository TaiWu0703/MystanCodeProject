"""
File: CheckerboardKarel.py
Name: 吳芊玳 Tai
----------------------------
When finished, this program should
draw a checkerboard pattern using
beepers, as described in Assignment 1.

The solution should work correctly
for all of the sample worlds provided
in the starter folder.
"""

from karel.stanfordkarel import *


def turn_right():
    for i in range(3):
        turn_left()


def turn_around():
    turn_left()
    turn_left()


def check():
    turn_around()
    move()
    if on_beeper():
        turn_around()
        move()
    else:
        turn_around()
        move()
        put_beeper()


def next_row():
    """
    Pre-condition: Facing north
    Pro-condition: Facing west
    """
    if on_beeper():
        move()
        turn_left()
        move()
    else:
        move()
        put_beeper()
        turn_left()
        move()


def fill_row_checkerboard():
    """
    Pre-condition: Facing east
    Pro-condition: Facing north
    """
    while front_is_clear():
        put_beeper()
        move()
        if front_is_clear():
            move()
    check()
    turn_left()


def main():
    """
    Pre-condition: Facing east
    Pro-condition: Facing north
    """
    if front_is_clear():
        while front_is_clear():
            fill_row_checkerboard()
            if front_is_clear():
                next_row()
                check()
                fill_row2_checkerboard()
                next_row2()
    else:
        if left_is_clear():
            turn_left()
            fill_row_checkerboard()
        else:
            put_beeper()


def next_row2():
    """
    Pre-condition: Facing north
    Pro-condition: Facing east
    """
    if front_is_clear():
        move()
        turn_right()


def fill_row2_checkerboard():
    """
    Pre-condition: Facing east
    Pro-condition: Facing north
    """
    while front_is_clear():
        if on_beeper():
            move()
            if front_is_clear():
                move()
                put_beeper()
        else:
            move()
            put_beeper()
            if front_is_clear():
                move()
    check()
    turn_right()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
