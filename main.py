from sprites import cat_sprite
import Terrain
import pynput
import os


def on_press(key):
    match key:
        case pynput.keyboard.Key.enter: # press enter to stop the game
            os._exit(0)

        case pynput.keyboard.Key.space:
            pass

def on_release(key):
    pass

while True:
    current_terrain = Terrain.generate_first_terrain(150)
    print(cat_sprite+current_terrain)
    with pynput.keyboard.Listener(
        on_press=on_press,
        on_release=on_release
    ) as listener:
        listener.join()


    # spaces = 0
    # print(" "*spaces + cat_sprite)
    # spaces += 1

