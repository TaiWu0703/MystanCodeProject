"""
File: extension3_MidpointKarel.py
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


def main():
    """
    Pre-condition: Facing east
    Pro-condition: Facing south
    """
    fast_slow_pointer()
    turn_around()
    while front_is_clear():
        move()
    put_beeper()


def fast_slow_pointer():
    """
    Pre-condition: Facing east
    Pro-condition: Facing north
    """
    while front_is_clear():
        move()
        turn_left()
        move()
        if front_is_clear():
            move()
        if front_is_clear():
            turn_right()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
