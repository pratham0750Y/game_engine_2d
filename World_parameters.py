import pygame as py

class World_parameters:

    directions={'left':0,'right':1,'top':2,'bottom':3,None:0}
    reverse_directions={"right":0,"left":1,"top":2,"bottom":3,None:0}

    entities=[]
    blocks=[]
    text=[]

    screen=None
    halfscreen=None
    screen_size=None
    chunk_size=None
    freezex=False
    freezey=False
    fps=60
    gravity=None

    camera_pos=py.Vector2(0,0)
    camera_follow=None
    camera_offset=py.Vector2(0,0)
    current_chunk=py.Vector2(0,0)

    background=None
    background_speed=1
    background_relative_pos=py.Vector2()
    background_size=None

    infinitex=False
    infinitey=False

    clock=None
    time=0
    frame=0

    count=0

    colors = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "yellow": (255, 255, 0),
    "cyan": (0, 255, 255),
    "magenta": (255, 0, 255),
    "orange": (255, 165, 0),
    "purple": (128, 0, 128),
    "pink": (255, 192, 203),
    "brown": (139, 69, 19),
    "gray": (128, 128, 128),
    "light_gray": (211, 211, 211),
    "dark_gray": (64, 64, 64),
    "lime": (0, 255, 0),
    "navy": (0, 0, 128),
    "gold": (255, 215, 0),
    "coral": (255, 127, 80),
    "turquoise": (64, 224, 208)
    }