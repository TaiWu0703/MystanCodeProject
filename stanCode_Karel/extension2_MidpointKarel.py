"""
File: extension2_MidpointKarel.py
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


def turn_around():
    turn_left()
    turn_left()


def check_front_clear():
    if front_is_clear():
        move()
    else:
        turn_right()
        move()


def check_and_put_beepers():
    while not on_beeper():
        put_beeper()
        check_front_clear()
    turn_right()
    move()
    turn_right()
    move()


def fill_beepers():
    """
    Pre-condition: Facing east
    Pro-condition: Facing south
    """
    while not on_beeper():
        turn_left()
        check_and_put_beepers()


def to_center():
    turn_right()
    move()


def find_midpoint():
    # south
    to_center()
    if front_is_clear():
        turn_left()
        while front_is_clear():
            move()


def main():
    """
    Pre-condition: Facing east
    Pre-condition: Facing south
    """
    if front_is_clear():
        fill_beepers()
        find_midpoint()
        clear_beepers()
        find_midpoint()
        put_beeper()
    else:
        put_beeper()


def clear_beepers():
    """
    Pre-condition: Facing east
    Pro-condition: Facing south
    """
    to_starting_point()
    while on_beeper():
        turn_left()
        check_and_pick_beepers()


def check_and_pick_beepers():
    while on_beeper():
        pick_beeper()
        check_front_clear()
    turn_right()
    move()
    turn_right()
    move()


def to_starting_point():
    """
    Pre-condition: Facing south
    Pro-condition: Facing east
    """
    turn_right()    # west
    while front_is_clear():
        move()
    turn_around()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
