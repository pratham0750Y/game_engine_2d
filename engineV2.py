import pygame as py

from Entity import Entity
from Block import Block 
from Text import Text,blitprint
from Image import Image
from World_parameters import World_parameters


class _default:
    pass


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





















































































