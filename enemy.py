from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from main import Game

import pygame
import math
import random

WIDTH = 600
HEIGHT = 400

class Creep(pygame.sprite.Sprite):
    
    def __init__(self):
        super().__init__()
        self.size = 25
        self.color = (255, 0, 0)
        self.screen_height = HEIGHT
        self.screen_width = WIDTH
        
        self.image = pygame.Surface((self.size, self.size))
        self.image.fill(self.color)


        # Spawn on a random edges
        edge = random.choice(["top", "bottom"])

        if edge == "top":
            self.y = 0 - self.size #spawns off screen
            self.x = random.randint(0, self.screen_width)

            self.target_x = random.randint(0, self.screen_width)
            self.target_y = self.screen_height + self.size #targets off screen

        if edge == "bottom":
            self.y = self.screen_height + self.size #targets off screen
            self.x = random.randint(0, self.screen_width)

            self.target_x = random.randint(0, self.screen_width)
            self.target_y = 0 - self.size #spawns off screen


        dx = self.target_x - self.x
        dy = self.target_y - self.y
        distance = math.hypot(dx, dy)

        self.dx = dx / distance
        self.dy = dy / distance

        #pick a random speed
        self.speed = random.randint(1, 6)

        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

    
    def update(self, game:Game):
        self.rect.x += self.dx * self.speed
        self.rect.y += self.dy * self.speed

        if (self.rect.top < 0 - 2 * self.size) or \
           (self.rect.bottom > HEIGHT + 2 * self.size):
            self.die(game)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


    def die(self, game:Game):
        self.kill()
        game.points += 1
        game.score_text.set_text(f"Score: {game.points}")
        game.audio_manager.point.play()