import pygame

WIDTH = 1220
HEIGHT = 750

pygame.init()

screen = pygame.display.set_mode([WIDTH, HEIGHT])

stars_bg = pygame.image.load("images/stars_bg.jpg")



class Rocket(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("images/imageedit_7_9639710215.png")
        self.rect = self.image.get_rect()

    def movement(self):
        

    

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    

    screen.blit(stars_bg, (0,0))
    pygame.display.update()



    




