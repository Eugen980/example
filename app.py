import pygame
pygame.init()


pygame.display.set_mode((600, 400))
pygame.display.set_caption('Example')
#pygame.display.set_icon(pygame.image.load(""))

clock = pygame.time.Clock()
FPS = 60

while 1:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()


    clock.tick(FPS)