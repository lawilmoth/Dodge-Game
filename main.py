import pygame

pygame.init()

WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge!")

running = True

player = pygame.Rect(300, 300, 25, 25)


while running:
    for event in pygame.event.get():
        
        if event.type == pygame.QUIT:
            running = False

    pygame.draw.rect(screen, (0, 255, 0), player)


    #Draws the screen
    pygame.display.flip()


pygame.quit()