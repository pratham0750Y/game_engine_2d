import pygame as py
from World_parameters import World_parameters
from Animation import Animation

class Entity:
    def __init__(self,pos,size,status=None,facing='right',image=None,colour=(255,0,0),velocity=(0,0),acceleration=(0,0),gravity=World_parameters.gravity,max_velocity=None,tag=None,collision=True,maxdirection=4):
        World_parameters.entities[pos[0]//World_parameters.chunk_size][pos[1]//World_parameters.chunk_size].append(self)

        self.id=World_parameters.count
        World_parameters.count+=1
        
        self.rec=py.Rect(pos[0],pos[1],size[0],size[1])
        self.prevpos=py.Vector2(pos)

        self.animation=Animation(image if image else colour,size,facing,status,reverse=True,maxdirection=maxdirection)
        self.facing=facing
        self.status=status

        self.vel=py.Vector2(velocity)
        self.acc=py.Vector2((0,gravity) if gravity is not None else acceleration)

        self.l=py.Rect(self.rec.x-1,self.rec.y,1,self.rec.height)
        self.r=py.Rect(self.rec.x+self.rec.width,self.rec.y,1,self.rec.height)
        self.t=py.Rect(self.rec.x,self.rec.y-1,self.rec.width,1)
        self.b=py.Rect(self.rec.x,self.rec.y+self.rec.height,self.rec.width,1)

        self.max_vel=py.Vector2(max_velocity) if max_velocity is not None else None
        self.tag=tag
        self.collision=collision
        self.load_radius=py.Vector2(size[0]//World_parameters.chunk_size+1,size[1]//World_parameters.chunk_size+1)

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

    def entity_entity_collision(self,entity):
        pass

    def entity_block_collision(self,block,direction):
        pass

    def update(self):
        pass

    def late_update(self):
        pass
 
    def moveTo(self,x,y):
            chunk_size=World_parameters.chunk_size
            if self.rec.x//chunk_size!=x//chunk_size or self.rec.y//chunk_size!=y//chunk_size:    
                if x//chunk_size>=len(World_parameters.entities) or y//chunk_size>=len(World_parameters.entities[0]) or x<0 or y<0:
                    raise IndexError("Entity cannot be moved outside the world boundaries.")
              
                World_parameters.entities[self.rec.x//chunk_size][self.rec.y//chunk_size].remove(self)
                World_parameters.entities[int(x//chunk_size)][int(y//chunk_size)].append(self)
    
            self.rec.x=x
            self.rec.y=y

    def focus(self,offset=(0,0)):
        World_parameters.camera_follow=self
        World_parameters.camera_pos=py.Vector2(self.rec.x,self.rec.y)
        World_parameters.camera_offset=py.Vector2(-offset[0],offset[1])
    
    def unfocus(self):
        World_parameters.camera_follow=None
        World_parameters.camera_offset=py.Vector2(0,0)
