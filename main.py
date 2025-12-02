from sprites import cat_sprite
import terrain
import pynput
import os
import time


def on_press(key):
    match key:
        case pynput.keyboard.Key.enter: # press enter to stop the game
            os._exit(0)

        case pynput.keyboard.Key.space:
            pass

def on_release(key):
    pass

listener = pynput.keyboard.Listener(
        on_press=on_press,
        on_release=on_release)
listener.start()


first_terrain = terrain.generate_first_terrain(150)
current_terrain = first_terrain
speed = 0.05 # speed is the time in seconds you sleep between every 'step'

while True:
    print(cat_sprite+current_terrain, end="\r", flush=True)
    current_terrain = current_terrain[1:len(current_terrain)] + terrain.generate_next_terrain_piece(current_terrain)

    time.sleep(speed)