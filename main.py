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
            global in_air, counter, jump_on_cooldown
            jump_on_cooldown = True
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
air_time = 14 # this means the cat stays in the air after jumping for air_time * speed amount of time
counter = 0
in_air = False
jump_on_cooldown = False
listener.start()

while True:
    print(chr(27) + "[H" + chr(27) + "[2J", end="") # chr(27) + [H says i give instruction with chr(27) move the cursor to the top left with [H and chr(27) + "[2J" gives the instruction to clear the screen

    if in_air and not jump_on_cooldown:
        print(cat_sprite)
        print(terrain.get_terrain_under_cat(current_terrain)+current_terrain[len(cat_sprite):], end="\033[F", flush=True)

        if counter % air_time == 0 and counter > 0:
            in_air = False
    else:
        jump_on_cooldown = False
        print("\n"+cat_sprite+current_terrain[len(cat_sprite):], end="\033[F", flush=True)
        if current_terrain[7] != "_" or current_terrain[0] != "_":
            break

    current_terrain = current_terrain[1:len(current_terrain)] + terrain.generate_next_terrain_piece(current_terrain)
    counter += 1
    time.sleep(speed)