from sprites import cat_sprite, small_rock, medium_rock, big_rock
import random

running = True
while running:
    running = False




def generate_terrain(space: int):
    terrain = ""

    counter = 0
    spaces_elapsed_since_last_obstacle = 0
    while counter <= space:
        # after a certain amoutn of nothing you put an obstacle
        multiple_to_target = random.randint(15, 25)
        if spaces_elapsed_since_last_obstacle % multiple_to_target == 0 and spaces_elapsed_since_last_obstacle != 0:
            obstacle = random.choice([small_rock, medium_rock, big_rock])
            spaces_elapsed_since_last_obstacle = 0
            terrain += obstacle
        else:
            terrain += "_"
            spaces_elapsed_since_last_obstacle += 1

        counter += 1

    return terrain