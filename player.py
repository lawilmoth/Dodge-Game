import pygame
import math

WIDTH = 600
HEIGHT = 400

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.PLAYER_SPAWN_X = 300
        self.PLAYER_SPAWN_Y = 300
        self.PLAYER_SPEED = 5
        self.x_speed = 0
        self.y_speed = 0
        self.moving_right = False
        self.moving_left = False
        self.moving_up = False
        self.moving_down = False

        self.rect =  pygame.Rect(self.PLAYER_SPAWN_X, self.PLAYER_SPAWN_Y, 25, 25)

    def update(self):
            if self.moving_right:
                x_speed = self.PLAYER_SPEED    
            elif self.moving_left:
                x_speed = -self.PLAYER_SPEED
            else:
                x_speed = 0
            
            if self.moving_up:
                y_speed = -self.PLAYER_SPEED 
            elif self.moving_down:
                y_speed = self.PLAYER_SPEED
            else: 
                y_speed = 0

            if x_speed != 0 and y_speed != 0:
                x_speed = math.sqrt(self.PLAYER_SPEED**2/2)
                y_speed = math.sqrt(self.PLAYER_SPEED**2/2)
                if self.moving_left:
                    x_speed *= -1
                if self.moving_up:
                    y_speed *= -1

            if (x_speed < 0 and self.rect.left > 0) or (x_speed > 0 and self.rect.right < WIDTH): 
                self.rect.x += x_speed
            if (y_speed < 0 and self.rect.top > 0) or (y_speed > 0 and self.rect.bottom < HEIGHT): 
                self.rect.y += y_speed