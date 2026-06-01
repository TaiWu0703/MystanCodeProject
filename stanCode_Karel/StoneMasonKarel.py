"""
File: StoneMasonKarel.py
Name: 吳芊玳 Tai
--------------------------------
At the start, this program does nothing.

Your task is to add the necessary code to guide Karel
to build stone columns that are five beepers tall
on each appropriate avenue, as described in Assignment 1.

Karel should finish on the last avenue at 1st Street, facing east.
"""

from karel.stanfordkarel import *


def move_4():
    for i in range(4):
        move()


def turn_around():
    turn_left()
    turn_left()


def fill_pillar():
    # Facing north
    for i in range(4):
        if on_beeper():
            move()
        else:
            put_beeper()
            move()
    if not on_beeper():
        put_beeper()


def main():
    """
    Pre-condition: Facing east
    Pro_condition: Facing east
    """
    turn_left()
    while front_is_clear():
        fill_pillar()
        move_to_button()
        move_to_next()


def move_to_next():
    # Facing east
    if front_is_clear():
        move_4()
        turn_left()


def move_to_button():
    """
    Pre-condition: Facing north
    Pro_condition: Facing east
    """
    turn_around()
    move_4()
    turn_left()


# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
