"""
File: CollectNewspaperKarel.py
Name: 吳芊玳 Tai
--------------------------------
At the start, this program does nothing.

Your task is to add the necessary code
to guide Karel to walk to the door of its house,
pick up the newspaper (represented by a beeper),
and then return to its original position
in the upper-left corner of the house.
"""

from karel.stanfordkarel import *


def main():
    """
    pre-condition: Karel is at the upper left corner of its house.
    post-condition: Karel is at the upper left corner of its house with a beeper.
    """
    move_to_beeper()
    pick_beeper()
    bring_beeper_back()
    put_beeper()


def move_to_beeper():
    """
    Pre-condition: Karel is in the upper-left corner of the house, facing east
    Post-condition: Karel is in front of the door, facing east.
    """
    turn_right()
    move()
    turn_left()
    move_3()


def bring_beeper_back():
    """
    Pre-condition: Karel is in front of the door, facing east.
    Post-condition: Karel is in the upper-left corner of the house, facing east
    """
    turn_around()
    move_3()
    turn_right()
    move()
    turn_right()


def turn_right():
    for i in range(3):
        turn_left()


def move_3():
    for i in range(3):
        move()


def turn_around():
    turn_left()
    turn_left()


# DO NOT EDIT CODE BELOW THIS LINE #

if __name__ == '__main__':
    execute_karel_task(main)
