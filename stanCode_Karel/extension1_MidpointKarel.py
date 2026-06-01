"""
File: extension1_MidpointKarel.py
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


def turn_around():
    turn_left()
    turn_left()


def fill_beeper():
    """
    Pre-condition: Facing east
    Pro-condition: Facing west
    """
    while front_is_clear():
        move()
        put_beeper()
    pick_beeper()
    turn_around()
    move()


def main():
    """
    Pre-condition: Facing east
    Pro-condition: At midpoint
    """
    if front_is_clear():
        fill_beeper()
        withdraw_beepers()
        put_beeper()
    else:
        put_beeper()


def withdraw_beepers():
    while on_beeper():
        pick_beeper()
        move()
        while on_beeper():
            move()
        turn_around()
        move()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
