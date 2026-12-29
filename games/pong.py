import pygame as py 
import game.game_engine_2d.engineV2 as engine
import random
from game.game_engine_2d.engineV2 import World_parameters,Entity,Block
from time import sleep

World_parameters.camera_pos.update(5,5)

screen=engine.init((600,600),(300,100),fps=60,chunks_size=100,freezex=True,freezey=True)
for x in range(0,700,100):
    Block((0,x),(5,100),colour="red")

for x in range(0,700,100):
    Block((605,x),(5,100),colour="red")

for x in range(0,700,100):
    Block((x,0),(100,5),colour="red")

for x in range(0,700,100):
    Block((x,605),(100,5),colour="red")



class Ball(Entity):

    def entity_entity_collision(self,entity):
        self.vel.x*=-1
        self.vel.y=random.randint(-5,5)

    def entity_block_collision(self,block,direction):
        if direction=="left" or direction=="right":
            lost()
        if direction=="top" or direction=="bottom":
            self.vel.y*=-1


class Paddle(Entity):
    pass



ball=Ball((300,300),(10,10),velocity=(5,0),colour="green")
player1=Paddle((5,250),(10,100),colour="white")
player2=Paddle((595,250),(10,100),colour="white")

running=True
text=engine.Text("YOU LOST",size=50,colour="red",pos=(200,300))
text.disable()

def lost():
    text.enable()
    global running
    running=False
    
while True:
    while running:
        for event in py.event.get():
            if event.type==py.QUIT:
                py.quit()
                exit()

        player1.vel.y=0
        player2.vel.y=0

        if ball.vel.x<0:
            if not ball.rec.y-10<player1.rec.centery<ball.rec.y+10:
                if player1.rec.centery>ball.rec.centery:
                    player1.vel.y=-5
                elif player1.rec.centery<ball.rec.centery:
                    player1.vel.y=5

        if py.key.get_pressed()[py.K_UP]:
            player2.vel.y=-5
        elif py.key.get_pressed()[py.K_DOWN]:
            player2.vel.y=5



        engine.objupdate()
        engine.drawall()
        py.display.update()

    while not py.key.get_pressed()[py.K_r]:
        for event in py.event.get():
            if event.type==py.QUIT:
                py.quit()
                exit()
        sleep(0.1)
    text.disable()
    running=True
    ball.moveTo(16,300)
    ball.vel.x=5
    player1.moveTo(5,250)
    player2.moveTo(595,250)
    
    engine.drawall()
    py.display.update()
    sleep(1)