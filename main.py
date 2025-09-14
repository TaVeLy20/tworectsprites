import pygame
import random

pygame.init()

bgcolor = pygame.Color("darkblue")
sprcol1 = pygame.Color("magenta")
sprcol2 = pygame.Color("yellow")

class sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)

        self.rect = self.image.get_rect()
    
    def move(self,pressed):
        
        global x
        global y
        
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT]: x -= 3
        if pressed[pygame.K_RIGHT]: x += 3
        if pressed[pygame.K_DOWN]: y += 3
        if pressed[pygame.K_UP]: y -= 3

        x = min(max(0, x), 400 - 30)
        y = min(max(0, y), 400 - 30)



allspriteslist = pygame.sprite.Group()

sp1 = sprite(sprcol1, 30, 40)
sp2 = sprite(sprcol2, 30, 40)

allspriteslist.add(sp1)
allspriteslist.add(sp2)

screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("two rectangles")
screen.fill(bgcolor)

x = random.randint(20, 380)
y = random.randint(20, 380)

z = random.randint(20, 380)

play = True

clock = pygame.time.Clock()

while play:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            play = False
    
    screen.fill((bgcolor))

    pressed = pygame.key.get_pressed()
    sp1.move(pressed)

    sp1.rect.x = x
    sp1.rect.y = y

    sp2.rect.x = z
    sp2.rect.y = z

    allspriteslist.draw(screen)
    
    pygame.display.flip()

    clock.tick(240)

pygame.quit()        