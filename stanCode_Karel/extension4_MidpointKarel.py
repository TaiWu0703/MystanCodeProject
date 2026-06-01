"""
File: extension4_MidpointKarel.py
Name: 吳芊玳 Tai
----------------------------
When finished, this program should leave a beeper
on the corner closest to the midpoint of 1st Street.

If 1st Street has an even number of corners,
either of the two central corners is acceptable.
Karel may use additional beepers while searching
for the midpoint, but must remove them before stopping.

The world can be of any size, and you may assume
that it is at least as tall as it is wide.
"""

from karel.stanfordkarel import *


def turn_right():
    for i in range(3):
        turn_left()


def fill_diagonal_beeper():
    # Move to diagonally corner
    put_beeper()
    move()
    while front_is_clear():
        turn_left()
        move()
        put_beeper()
        turn_right()
        move()
    turn_left()
    move()
    put_beeper()


def move_to_next():
    turn_around()
    while front_is_clear():
        move()
    turn_around()


def turn_around():
    turn_left()
    turn_left()


def main():
    """
    Pre-condition: Facing east
    Pro-condition: Facing south
    """
    if front_is_clear():
        fill_diagonal_beeper()
        move_to_next()
        fill_diagonal_beeper()
        withdraw_beeper()
        find_midpoint()
    else:
        put_beeper()


def to_starting_point():
    while not facing_east():
        turn_left()
    turn_around()
    while front_is_clear():
        move()
    turn_around()
    # Facing east


def find_center():
    # east
    while not on_beeper():
        if front_is_clear():
            move()
            turn_left()
            move()
            turn_right()
        else:
            turn_around()
            move()


def check_beeper():
    """
    Pre-condition: Facing east
    Pro-condition: Facing south
    """
    turn_left()
    move()
    turn_right()
    move()
    if on_beeper():
        pick_beeper()
    turn_around()
    move()
    turn_left()


def find_midpoint():
    to_starting_point()
    find_center()
    if front_is_clear():
        check_beeper()
    else:
        pick_beeper()
        turn_left()
        move()
        turn_left()
    while front_is_clear():
        move()
        if on_beeper():
            pick_beeper()
    put_beeper()
    # Facing south


def check():
    while front_is_clear():
        if on_beeper():
            move()
            if on_beeper():
                pick_beeper()
            else:
                turn_around()
                move()
                pick_beeper()
                turn_around()
            if front_is_clear():
                move()
        else:
            move()


def pick_row():
    """
    Pre-condition: Facing east
    Pre-condition: Facing west
    """
    while front_is_clear():
        check()
    turn_right()
    if on_beeper():
        pick_beeper()
    if front_is_clear():
        move()
        turn_right()


def next_row():
    """
    Pre-condition: Facing west
    Pre-condition: Facing east
    """
    while front_is_clear():
        check()
    turn_left()
    if on_beeper():
        pick_beeper()
    if front_is_clear():
        move()
        turn_left()


def withdraw_beeper():
    turn_around()   # east
    while front_is_clear():
        pick_row()
        next_row()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
