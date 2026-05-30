import pygame
import sys
from setting import *
from model import Khoivuong
from map import tiledmap
from camera import Camera

pygame.init()
screen=pygame.display.set_mode((Screen_Width,Screen_Height))
pygame.display.set_caption("Troll Block")
clock = pygame.time.Clock()

map1 = tiledmap("gach.tmx")

nguoi_choi=Khoivuong(80,80,25)

camera = Camera(map1.width,map1.height)

pygame.mixer.init()
pygame.mixer.music.load('../assets/music.mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

sfx_chet= pygame.mixer.Sound('../assets/chet.wav')
sfx_chet.set_volume(0.6)

font_win = pygame.font.SysFont("Arial",50)
game_over_win = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    camera.update(nguoi_choi)
    if not game_over_win:
        nguoi_choi.update(map1.walls,map1.gach_dau,map1.gach_mat,map1.width)
        if nguoi_choi.rect.x >= 3900:
            game_over_win = True
    else:
        nguoi_choi.vel_x = 0
        nguoi_choi.vel_y = 0
    gai_don= False
    for gai in map1.gai:
        khoang_cach_x = abs(nguoi_choi.rect.centerx - gai.rect.centerx)
        if khoang_cach_x < 80 and not gai.is_active:
            for g in map1.gai:
                khoang_cach_gai= abs(gai.rect.centerx - g.rect.centerx)
                if khoang_cach_gai < 150:
                    g.is_active = True
    for gai in map1.gai:
        if gai.is_active:
            gai.rect.y -= 12
            if gai.rect.y < gai.target_y:
                gai.rect.y = gai.target_y
        if pygame.sprite.collide_rect(nguoi_choi,gai) and (gai.rect.y <= gai.target_y + 10):
            print("Choi lai di he")
            sfx_chet.play()
            nguoi_choi.rect.x = 80
            nguoi_choi.rect.y = 80
            nguoi_choi.vel_y = 0
            for g in map1.gai:
                g.is_active = False
                g.rect.y = g.start_y
            for block in map1.gach_dau:
                block.is_revealed = False
            for block in map1.gach_mat:
                block.is_broken = False

    screen.fill(Black)
    map1.draw(screen,camera)
    screen.blit(nguoi_choi.image,camera.apply(nguoi_choi))

    if game_over_win:
        text_surface = font_win.render("Ban da thang",True,(0,255,0))
        text_rect = text_surface.get_rect(center=(Screen_Width//2,Screen_Height//2))
        screen.blit(text_surface,text_rect)

    pygame.display.flip()
    clock.tick(FPS)