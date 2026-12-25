import pygame as py
from functools import lru_cache

class _default:
    pass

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

def init(screensize,world_size,freezex=False,freezey=False,fps=60,gravity=None,chunks_size=100):
    py.init()
    py.font.init()

    World_parameters.screen_size=py.Vector2(screensize)
    World_parameters.halfscreen=py.Vector2(screensize[0]/(2*chunks_size),screensize[1]/(2*chunks_size))

    entities=World_parameters.entities
    blocks=World_parameters.blocks

    for x in range(0,world_size[0]):
        entities.append([])
        blocks.append([])
        for _ in range(0,world_size[1]):
            entities[x].append([])
            blocks[x].append([])

    World_parameters.freezex=freezex
    World_parameters.freezey=freezey
    
    World_parameters.chunk_size=chunks_size
    World_parameters.screen=py.display.set_mode(screensize)

    World_parameters.fps=fps
    World_parameters.gravity=gravity

    World_parameters.clock=py.time.Clock()

    World_parameters.background=py.surface.Surface(World_parameters.screen_size)
    World_parameters.background_size=py.Vector2(World_parameters.screen_size)
    return World_parameters.screen

def camera_update():
    if World_parameters.camera_follow is not None:
        World_parameters.camera_pos=py.Vector2(World_parameters.camera_follow.rec.x if not World_parameters.freezex else World_parameters.camera_pos.x, World_parameters.camera_follow.rec.y if not World_parameters.freezey else World_parameters.camera_pos.y)+World_parameters.camera_offset
        World_parameters.camera_pos-=World_parameters.camera_offset
        World_parameters.background_relative_pos=py.Vector2(World_parameters.camera_follow.rec.x if not World_parameters.freezex else World_parameters.camera_pos.x, World_parameters.camera_follow.rec.y if not World_parameters.freezey else World_parameters.camera_pos.y)*World_parameters.background_speed
    
    if World_parameters.infinitex:
        World_parameters.background_relative_pos.x%=World_parameters.background_size.x
    
    if World_parameters.infinitey:
        World_parameters.background_relative_pos.y%=World_parameters.background_size.y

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

class Text:
    
    def __init__(self,text,pos,size=20,colour=(255,255,255),font="Arial",antialias=True):
        World_parameters.text.append(self)
        
        self.text=text
        self.pos=pos
        self.font=_font(size,font)
        self.colour=colour
        self.antialias=antialias
        self.size=size
        self.active=True

    def update(self,text=None,pos=None,size=None,colour=None,font=None,antialias=None):
        if text is not None:
            self.text=text
        if pos is not None:
            self.pos=pos
        if size is not None or font is not None:
            self.font=_font(size if size is not None else self.size,font if font is not None else self.font.get_name())
        if colour is not None:
            self.colour=colour
        if antialias is not None:
            self.antialias=antialias

    @lru_cache(maxsize=128)
    def _render_cache(self,text,antialias,colour):
        return self.font.render(text,antialias,colour)

    def disable(self):
        if self.active:
            World_parameters.text.remove(self)
            self.active=False

    def enable(self):
        if not self.active:
            World_parameters.text.append(self)
            self.active=True

    def draw(self):
        World_parameters.screen.blit(self._render_cache(self.text,self.antialias,self.colour),self.pos)

def blitprint(text,pos,size=20,colour=(255,255,255),font="Arial",antialias=True):
        font=_font(size,font)
        World_parameters.screen.blit(font.render(text,antialias,colour),pos)

@lru_cache(maxsize=128)
def _font(size=20,font="Arial"):
    font=py.font.SysFont(font,size)
    return font


def set_background(image,speed=1,infinitex=False,infinitey=False,start=(0,0),processed=False):
    World_parameters.background_size=py.Vector2(image.get_size())
    World_parameters.background=image
    World_parameters.background_speed=speed
    World_parameters.infinitex=infinitex
    World_parameters.infinitey=infinitey
    World_parameters.background_relative_pos.update(start)
    World_parameters.background_size=py.Vector2(image.get_size())
    surface=None
    if not processed:  
        x=World_parameters.background_size.x
        y=World_parameters.background_size.y
        if World_parameters.infinitex:
            x+=World_parameters.screen_size.x
        if World_parameters.infinitey:
            y+=World_parameters.screen_size.y
        surface=py.surface.Surface((x,y))
        surface.blit(image,(0,0))
        if World_parameters.infinitex:
            surface.blit(surface,(World_parameters.background_size.x,0))
        if World_parameters.infinitey:
            surface.blit(surface,(0,World_parameters.background_size.y))

    World_parameters.background=image if processed else image if surface is None else surface
    return World_parameters.background

def objupdate():

    World_parameters.clock.tick(World_parameters.fps)

    entities=World_parameters.entities
    blocks=World_parameters.blocks
    current_chunk=World_parameters.current_chunk
    startx=int(max(0,current_chunk.x-1))
    starty=int(max(0,current_chunk.y-1))
    endx=int(min(len(World_parameters.blocks),current_chunk.x+World_parameters.screen_size.x//World_parameters.chunk_size+1))
    endy=int(min(len(World_parameters.blocks[0]),current_chunk.y+World_parameters.screen_size.y//World_parameters.chunk_size+1))
    World_parameters.time+=1

    if World_parameters.time%15==0:
        World_parameters.frame+=1

    #entity update
    for x in range(startx,endx):
        for y in range(starty,endy):
            for entity in entities[x][y]:

                entity.prevpos.update(entity.rec.x,entity.rec.y)
               
                entity.vel+=entity.acc

                if entity.max_vel is not None:
                    entity.vel.x=max(min(entity.vel.x,entity.max_vel.x),-entity.max_vel.x)
                    entity.vel.y=max(min(entity.vel.y,entity.max_vel.y),-entity.max_vel.y)

                
                entity.update()

            for block in blocks[x][y]:
                block.update()

    #collision detection
    for x in range(startx,endx):
        for y in range(starty,endy):
            for entity in entities[x][y]:

                entity.moveTo(entity.rec.x,entity.rec.y+entity.vel.y)
                
                for r in range(-1,int(entity.load_radius.x)+1):
                    for c in range(-1,int(entity.load_radius.y)+1):
                        #eneity-entity collision
                        for entity2 in entities[x+r][y+c]:
                                if entity.id<entity2.id:
                                    if entity!=entity2 and entity.rec.colliderect(entity2.rec):
                                        entity.entity_entity_collision(entity2)
                                        entity2.entity_entity_collision(entity)
                        #entity-block collision y direction
                        if entity.collision:
                            for block in blocks[x+r][y+c]:
                                if entity.rec.colliderect(block.top) and entity.vel.y>0:
                                    entity.moveTo(entity.rec.x,block.top.y-entity.rec.height+1)
                                    if entity.prevpos.y==entity.rec.y:
                                        entity.vel.y=0
                                    entity.entity_block_collision(block,'top')
                                elif entity.rec.colliderect(block.bottom) and entity.vel.y<0:
                                    entity.moveTo(entity.rec.x,block.bottom.y)
                                    if entity.prevpos.y==entity.rec.y:
                                        entity.vel.y=0
                                    entity.entity_block_collision(block,'bottom')

                entity.moveTo(entity.rec.x+entity.vel.x,entity.rec.y)
                
                for r in range(-1,int(entity.load_radius.x)+1):
                    for c in range(-1,int(entity.load_radius.y)+1):
                        #entity-block collision x direction
                        if entity.collision:
                            for block in blocks[x+r][y+c]:
                                if entity.rec.colliderect(block.left) and entity.vel.x>0:
                                    entity.moveTo(block.left.x-entity.rec.width+1,entity.rec.y)
                                    if entity.prevpos.x==entity.rec.x:
                                        entity.vel.x=0
                                    entity.entity_block_collision(block,'left')
                                elif entity.rec.colliderect(block.right) and entity.vel.x<0:
                                    entity.moveTo(block.right.x,entity.rec.y)
                                    if entity.prevpos.x==entity.rec.x:
                                        entity.vel.x=0
                                    entity.entity_block_collision(block,'right')
                                    
                                

    #late update
    for x in range(startx,endx):
        for y in range(starty,endy):
            for entity in entities[x][y]:
                entity.late_update()

            for block in blocks[x][y]:
                block.late_update()

    camera_update()

def drawall():
    
    entities=World_parameters.entities
    blocks=World_parameters.blocks
    current_chunk=World_parameters.current_chunk
    current_chunk.update(int(World_parameters.camera_pos.x//World_parameters.chunk_size),int(World_parameters.camera_pos.y//World_parameters.chunk_size))
    startx=int(max(0,current_chunk.x-1+World_parameters.camera_offset.x//World_parameters.chunk_size))
    starty=int(max(0,current_chunk.y-1-World_parameters.camera_offset.y//World_parameters.chunk_size))
    endx=int(min(len(World_parameters.blocks),current_chunk.x+World_parameters.screen_size.x//World_parameters.chunk_size+1))
    endy=int(min(len(World_parameters.blocks[0]),current_chunk.y+World_parameters.screen_size.y//World_parameters.chunk_size+1))

    offsetx=-World_parameters.camera_offset.x-World_parameters.camera_pos.x
    offsety=World_parameters.camera_offset.y-World_parameters.camera_pos.y 
    background_size=World_parameters.background_size
    relative_pos=World_parameters.background_relative_pos

    World_parameters.screen.fill((0,0,0))
    World_parameters.screen.blit(World_parameters.background,(0,0),(World_parameters.background_relative_pos.x,World_parameters.background_relative_pos.y,World_parameters.screen_size.x,World_parameters.screen_size.y))
        
    for x in range(startx,endx):
        for y in range(starty,endy):
            for block in blocks[x][y]:
                World_parameters.screen.blit(block.animation[block.facing,block.status],(block.rec.x+offsetx,block.rec.y+offsety))
            for entity in entities[x][y]:
                World_parameters.screen.blit(entity.animation[entity.facing,entity.status],(entity.rec.x+offsetx,entity.rec.y+offsety))

    for text in World_parameters.text:
        text.draw()





















































































