import pygame
from setting import *

class Camera:
    def __init__(self,width,height):
        self.camera = pygame.rect.Rect(0,0,width,height)
        self.width = width
        self.height = height
    def apply(self,entity):
        return entity.rect.move(self.camera.topleft)
    def apply_rect(self,rect):
        return rect.move(self.camera.topleft)
    def update(self,target):
        x = -target.rect.centerx + int(Screen_Width/2)
        y = -target.rect.centery + int(Screen_Height/2)
        x= min(0, x)
        y= min(0, y)
        x= max(-(self.width - Screen_Width), x)
        y= max(-(self.height - Screen_Height), y)
        self.camera = pygame.rect.Rect(x,y,self.width,self.height)