import pygame
from setting import *

class Khoivuong(pygame.sprite.Sprite):
    def __init__(self,x,y,size):
        super().__init__()
        self.image=pygame.Surface([size,size])
        self.image.set_colorkey((0,0,0))
        MAU_THAN=(120,180,180)
        MAU_MAT=(255,255,255)
        LONG_MAT=(0,0,0)
        pygame.draw.rect(self.image,MAU_THAN,(0,0,size,size))
        eye_size=size//5
        offset=size//4
        pygame.draw.rect(self.image,MAU_MAT,(offset,offset,eye_size,eye_size))
        pygame.draw.rect(self.image,LONG_MAT,(offset + 2,offset + 2,eye_size // 2,eye_size // 2))
        mat_phai=size-offset-eye_size
        pygame.draw.rect(self.image, MAU_MAT, (mat_phai , offset , eye_size, eye_size))
        pygame.draw.rect(self.image,LONG_MAT,(mat_phai + 2,offset + 2,eye_size // 2,eye_size // 2))
        self.rect=self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.vel_x = 0
        self.vel_y = 0
        self.is_jumping=True
    def update(self,gach,gach_dau,gach_mat,map_width = 0):
        Phim = pygame.key.get_pressed()

        self.vel_x = 0
        if Phim[pygame.K_LEFT]:
            self.vel_x = -Player_Speed
        if Phim[pygame.K_RIGHT]:
            self.vel_x = Player_Speed
        self.rect.x += self.vel_x

        for wall in gach:
            if self.rect.colliderect(wall.rect):
                if self.vel_x > 0:
                    self.rect.right=wall.rect.left
                if self.vel_x < 0:
                    self.rect.left=wall.rect.right

        if Phim[pygame.K_UP] and not self.is_jumping:
            self.vel_y = Jump_Force
            self.is_jumping = True

        self.vel_y += Gravity
        self.rect.y += self.vel_y
        for block in gach_dau:
            if not block.is_revealed:
                if self.rect.colliderect(block.rect) and self.vel_y<0:
                    if self.rect.top <= self.rect.bottom and self.rect.bottom > block.rect.bottom:
                        block.is_revealed=True
                        gach.add(block)
                        self.rect.top = block.rect.bottom
                        self.vel_y = 0

        for wall in gach:
            if self.rect.colliderect(wall.rect):
                if self.vel_y > 0:
                    self.rect.bottom=wall.rect.top
                    self.vel_y = 0
                    self.is_jumping = False
                if self.vel_y < 0:
                    self.rect.top=wall.rect.bottom
                    self.vel_y = 0

        for block in gach_mat:
            if not block.is_broken:
               if self.rect.colliderect(block.rect):
                   if self.rect.bottom <= block.rect.top +10 and self.vel_y >= 0:
                       block.is_broken = True
                       self.is_jumping = True

        if self.rect.left < 0:
            self.rect.left = 0
        if map_width and self.rect.right > map_width:
            self.rect.right = map_width
