import pygame as py
from World_parameters import World_parameters
from functools import lru_cache

class Image:
    
    def __init__(self,path):
        self.current=0
        self.image=None
        self.tempx=0
        self.image_size=py.Vector2(0,0)
        self.raw_image=[[]]
        self.add(path)
        self.inserted=[]

    def add(self,image,size=World_parameters.screen_size):
        img=Image.load(image,alpha=False,size=size)
        self.raw_image[self.current].append(img)
        self.tempx+=img.size[0]

    @lru_cache(maxsize=128)
    @staticmethod
    def load(path,alpha=True,size=None,fit_screen=False,flip=False):
    
        if '.' not in path:
            if type(path)!=tuple:
                path=World_parameters.colors[path]
            img=py.surface.Surface(size)
            img.fill(path)
        else:
            if alpha:
                img=py.image.load(path).convert_alpha()
            else:
                img=py.image.load(path).convert()
    
        if fit_screen:
            img=py.transform.smoothscale(img,World_parameters.screen_size)
        elif size is not None:
            img=py.transform.smoothscale(img,size)
        else:
            img=py.transform.smoothscale(img,World_parameters.screen_size)

        if flip:
            if flip=='h':
                img=py.transform.flip(img,True,False)
            elif flip=='v':
                img=py.transform.flip(img,False,True)
            elif flip=='hv':
                img=py.transform.flip(img,True,True)

        return img

    def next(self):
        self.current+=1
        self.raw_image.append([])
        self.image_size.y+=self.raw_image[self.current-1][0].size[1]
        self.image_size.x=max(self.tempx,self.image_size.x)
        self.tempx=0

    def pad(self,x,y):
        self.raw_image[self.current].append(py.surface.Surface((x,y)))
        self.tempx+=x

    def insert(self,image,pos,size=World_parameters.screen_size):
        self.inserted.append((Image.load(image,alpha=False,size=size),pos))
        
    def compile(self):
        self.image_size.x=max(self.tempx,self.image_size.x)
        image=py.surface.Surface(self.image_size)
        pos=py.Vector2(0,0)
        layer=0
        for y in self.raw_image:
            for x in y:
                image.blit(x,pos)
                pos.x+=x.size[0]
            pos.x=0
            pos.y+=self.raw_image[layer][0].size[1]
            layer+=1
        image.blits(self.inserted)
        self.image=image
        del self.raw_image,self.current,self.image_size,self.inserted
        return image
