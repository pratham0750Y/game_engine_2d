import pygame as py
from World_parameters import World_parameters
from functools import lru_cache

def blitprint(text,pos,size=20,colour=(255,255,255),font="Arial",antialias=True):
    font=Text._font(size,font)
    World_parameters.screen.blit(font.render(text,antialias,colour),pos)

@lru_cache(maxsize=128)
def _font(size=20,font="Arial"):
    font=py.font.SysFont(font,size)
    return font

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