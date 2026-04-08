import pygame

pygame.init()

WIDTH = 600
HEIGHT = 400
PLAYER_SPAWN_X = 300
PLAYER_SPAWN_Y = 300
PLAYER_SPEED = 5
x_speed = 0
y_speed = 0
CLOCK_SPEED = 60 # FPS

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
                x_speed = -PLAYER_SPEED
            if event.key == pygame.K_RIGHT:
                x_speed = PLAYER_SPEED
            if event.key == pygame.K_UP:
                y_speed = -PLAYER_SPEED
            if event.key == pygame.K_DOWN:
                y_speed = PLAYER_SPEED

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                x_speed = 0
            if event.key == pygame.K_RIGHT:
                x_speed = 0
            if event.key == pygame.K_UP:
                y_speed = 0
            if event.key == pygame.K_DOWN:
                y_speed = 0

    if (x_speed < 0 and player.left > 0) or (x_speed > 0 and player.right < WIDTH): 
        player.x += x_speed

    player.y += y_speed


    screen.fill((0,0,0))
    
    pygame.draw.rect(screen, (0, 255, 0), player)


    #Draws the screen
    pygame.display.flip()


pygame.quit()