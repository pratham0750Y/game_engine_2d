import pygame as py
from World_parameters import World_parameters
from Animation import Animation

class Block:
    def __init__(self,pos,size,status=None,image=None,colour=(0,255,0),tag=None,maxdirection=1):
        World_parameters.blocks[pos[0]//World_parameters.chunk_size][pos[1]//World_parameters.chunk_size].append(self)

        self.id=World_parameters.count
        World_parameters.count+=1

        self.rec=py.Rect(pos[0],pos[1],size[0],size[1])
        self.animation=Animation(image if image else colour,size,None,status,reverse=False,maxdirection=maxdirection)

        self.status=status
        self.facing=None
        
        self.l=py.Rect(self.rec.x-1,self.rec.y,1,self.rec.height)
        self.r=py.Rect(self.rec.x+self.rec.width,self.rec.y,1,self.rec.height)
        self.t=py.Rect(self.rec.x,self.rec.y-1,self.rec.width,1)
        self.b=py.Rect(self.rec.x,self.rec.y+self.rec.height,self.rec.width,1)

        self.tag=tag

    @property
    def left(self):
            self.l.x=self.rec.x-1
            self.l.y=self.rec.y
            return self.l

    @property
    def right(self):
        self.r.x=self.rec.right
        self.r.y=self.rec.y
        return self.r

    @property
    def top(self):
        self.t.x=self.rec.x
        self.t.y=self.rec.y-1
        return self.t

    @property
    def bottom(self):
        self.b.x = self.rec.x
        self.b.y = self.rec.bottom
        return self.b
            
    def update(self):
        pass

    def late_update(self):
        pass

    def moveTo(self,x,y):
            chunk_size=World_parameters.chunk_size
            if self.rec.x//chunk_size!=x//chunk_size or self.rec.y//chunk_size!=y//chunk_size:    
                if x//chunk_size>=len(World_parameters.blocks) or y//chunk_size>=len(World_parameters.blocks[0]) or x<0 or y<0:
                    raise IndexError("Block cannot be moved outside the world boundaries.")
                World_parameters.blocks[self.rec.x//chunk_size][self.rec.y//chunk_size].remove(self)
                World_parameters.blocks[x//chunk_size][y//chunk_size].append(self)
            self.rec.x=x
            self.rec.y=y