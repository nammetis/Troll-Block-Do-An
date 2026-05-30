import pygame

pygame.init()
pygame.mixer.music.load('../assets/music.mp3')
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

sfx_chet = pygame.mixer.Sound('../assets/chet.wav')
sfx_chet.set_volume(0.6)