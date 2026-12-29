import pygame as py
from World_parameters import World_parameters
from Image import Image

class Animation:
    def __init__(self,image,size,direction=None,status=None,reverse=True,maxdirection=4):
        self.image=[{} for _ in range(maxdirection)]
        if status not in self.image[World_parameters.directions[direction]]:
            self.image[World_parameters.directions[direction]][status]=[]
        self.image[World_parameters.directions[direction]][status].append(Image.load(image,size=size))
        if reverse:
            if status not in self.image[World_parameters.reverse_directions[direction]]:
                self.image[World_parameters.reverse_directions[direction]][status]=[]
            self.image[World_parameters.reverse_directions[direction]][status].append(Image.load(image,size=size,flip='h' if direction=='right' or direction=='left' else 'v'))

    def add(self,image,size,direction,status,reverse=True):
        for image,size,direction,status in zip(image,size,direction,status):
            if status not in self.image[World_parameters.directions[direction]]: 
                self.image[World_parameters.directions[direction]][status]=[]
            self.image[World_parameters.directions[direction]][status].append(Image.load(image,size=size))
            if reverse:
                if status not in self.image[World_parameters.reverse_directions[direction]]:
                    self.image[World_parameters.reverse_directions[direction]][status]=[]
                self.image[World_parameters.reverse_directions[direction]][status].append(Image.load(image,size=size,flip='h' if direction=='right' or direction=='left' else 'v'))

    def __getitem__(self,key):
        img=self.image[World_parameters.directions[key[0] if key[0] else None]][key[1]]
        return img[World_parameters.frame%len(img)]