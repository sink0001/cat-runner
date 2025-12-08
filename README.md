# Terminal Cat Runner
## This is a simple obstacle jumping game in the terminal
---
### dependencies:
- Python 3.x
- pynput

how to install pynput using pythons built-in pip:
```
pip install pynput
```
---
## Example
run main.py to play:
```
ᓚ₍^..^₎_________________________/@\________________/@@\_________________/@\__________________/@@\_____________________/@%@\_______________/@@\__________________/@%@\__________________
```
- Jump with space
- Stop the game by hitting Enter
---
## Change Settings
If you would like to tweak things such as air time, speed or the map size (the argument passed to first terrain generation) you can do so here:
```
first_terrain = terrain.generate_first_terrain(150)
current_terrain = first_terrain
speed = 0.05 # speed is the time in seconds you sleep between every 'step'
air_time = 14 # this means the cat stays in the air after jumping for air_time * speed amount of time
counter = 0
in_air = False
jump_on_cooldown = False
listener.start()
```