from sprites import cat_sprite
import terrain
import pynput
import os
import time

print(chr(27) + "[2J")

def on_press(key):
    match key:
        case pynput.keyboard.Key.enter: # press enter to stop the game
            os._exit(0)

        case pynput.keyboard.Key.space:
            global in_air, counter
            in_air = True
            counter = 0

def on_release(key):
    pass

listener = pynput.keyboard.Listener(
        on_press=on_press,
        on_release=on_release)


first_terrain = terrain.generate_first_terrain(150)
current_terrain = first_terrain
speed = 0.05 # speed is the time in seconds you sleep between every 'step'
air_time = 5 # this means the cat stays in the air after jumping for air_time * speed amount of time
counter = 0
in_air = False
listener.start()

while True:
    print("", end="\033[F\033[K", flush=True)
    if in_air:
        print(cat_sprite)
        print("_"*len(cat_sprite)+current_terrain, end="\033[F", flush=True)
        if counter % air_time == 0 and counter > 0:
            in_air = False
    else:
        print("\n"+cat_sprite+current_terrain, end="\033[F", flush=True) # the control code "\033[F" moves the cursor to the start of one line above the line this was printed in

    current_terrain = current_terrain[1:len(current_terrain)] + terrain.generate_next_terrain_piece(current_terrain)
    counter += 1
    time.sleep(speed)