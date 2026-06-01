"""
File: MidpointKarel.py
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


def checkerboard_row():
    # east
    while front_is_clear():
        put_beeper()
        move()
        if front_is_clear():
            move()
    check()


def move_to_left():
    pick_beeper()
    while front_is_clear():
        move()
    put_beeper()


def back_to_right():
    turn_around()
    while front_is_clear():
        move()
    turn_around()


def collect_to_left():
    """
    Pre-condition: Facing east
    Post-condition: Facing west
    """
    turn_around()
    while front_is_clear():
        if on_beeper():
            move_to_left()
            back_to_right()
        else:
            move()


def withdraw_beepers():
    """
    Pre-condition: Facing west
    Pro-condition: Facing east
    """
    while front_is_clear():
        move()
    turn_around()
    move()
    while on_beeper():
        pick_beeper()
        move()


def main():
    """
    Pre-condition: Facing east
    Pro-condition: At midpoint, facing west
    """
    if front_is_clear():
        checkerboard_row()
        collect_to_left()
        find_midpoint()
        withdraw_beepers()
        move_to_midpoint()
    else:
        put_beeper()


def move_to_midpoint():
    """
    Pre-condition: Facing east
    Pro-condition: Facing west
    """
    turn_around()
    move()
    if front_is_clear():
        move()
    pick_beeper()
    put_beeper()


def walk_beeper_bridge():
    if front_is_clear():
        while on_beeper():
            move()


def back_to_left():
    turn_around()
    while front_is_clear():
        move()


def find_midpoint():
    # west
    while on_beeper():
        turn_around()   # east
        pick_beeper()
        move()
        walk_beeper_bridge()
        put_beeper()
        back_to_left()  # west
    put_beeper_on_midpoint()


def put_beeper_on_midpoint():
    # west
    turn_around()
    move()
    walk_beeper_bridge()
    turn_around()
    move()
    if front_is_clear():
        move()
        put_beeper()
    else:
        turn_around()
        move()

# DO NOT EDIT CODE BELOW THIS LINE #


if __name__ == '__main__':
    execute_karel_task(main)
