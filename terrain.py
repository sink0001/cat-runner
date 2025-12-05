from sprites import cat_sprite, small_rock, medium_rock, big_rock
import random


def generate_first_terrain(space: int) -> str:
    terrain = ""

    counter = 0
    spaces_elapsed_since_last_obstacle = 0
    while counter < space:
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


def generate_next_terrain_piece(current_terrain: str) -> str:
    number_of_chars_between_obstacles = random.randint(15, 25)
    if len(set(current_terrain[len(current_terrain)-number_of_chars_between_obstacles:])) == 1:
        obstacle_or_not = random.randint(1, 4) # 1/4 chance of no obstacle after the required number of steps
        if obstacle_or_not != 1:
            next_piece = random.choice([small_rock, medium_rock, big_rock])
            return next_piece
    return "_"


def get_terrain_under_cat(current_terrain: str) -> str:
    return current_terrain[:len(cat_sprite)]