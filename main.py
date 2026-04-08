import pygame
import math

pygame.init()

WIDTH = 600
HEIGHT = 400
PLAYER_SPAWN_X = 300
PLAYER_SPAWN_Y = 300
CLOCK_SPEED = 60 # FPS


PLAYER_SPEED = 5
x_speed = 0
y_speed = 0
moving_right = False
moving_left = False
moving_up = False
moving_down = False


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dodge!")

running = True

player = pygame.Rect(PLAYER_SPAWN_X, PLAYER_SPAWN_Y, 25, 25)
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                moving_left = True
            if event.key == pygame.K_RIGHT:
                moving_right = True
            if event.key == pygame.K_UP:
                moving_up = True
            if event.key == pygame.K_DOWN:
                moving_down = True
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                moving_left = False
            if event.key == pygame.K_RIGHT:
                moving_right = False
            if event.key == pygame.K_UP:
                moving_up = False
            if event.key == pygame.K_DOWN:
                moving_down = False
                

    if moving_right:
        x_speed = PLAYER_SPEED    
    elif moving_left:
        x_speed = -PLAYER_SPEED
    else:
        x_speed = 0
    
    if moving_up:
        y_speed = -PLAYER_SPEED 
    elif moving_down:
        y_speed = PLAYER_SPEED
    else: 
        y_speed = 0

    if x_speed != 0 and y_speed != 0:
        x_speed = math.sqrt(PLAYER_SPEED**2/2)
        y_speed = math.sqrt(PLAYER_SPEED**2/2)
        if moving_left:
            x_speed *= -1
        if moving_up:
            y_speed *= -1

    if (x_speed < 0 and player.left > 0) or (x_speed > 0 and player.right < WIDTH): 
        player.x += x_speed
    if (y_speed < 0 and player.top > 0) or (y_speed > 0 and player.bottom < HEIGHT): 
        player.y += y_speed


    screen.fill((0,0,0))
    
    pygame.draw.rect(screen, (0, 255, 0), player)


    #Draws the screen
    pygame.display.flip()


pygame.quit()