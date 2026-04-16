import pygame
import math
import random
from player import Player
from enemy import Creep
from audio_manager import AudioManager
from text import Text
import time


class Game:
    def __init__(self):
        
        pygame.init()
        pygame.display.set_caption("Dodge!")
        self.audio_manager = AudioManager()
        self.WIDTH = 600
        self.HEIGHT = 400
        self.CLOCK_SPEED = 60 # FPS
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        self.running = True
        self.player = Player()
        self.player_group = pygame.sprite.GroupSingle(self.player)
        self.enemies = pygame.sprite.Group()
        self.clock = pygame.time.Clock()
        self.points = 0
        self.level = 1
        self.font = pygame.font.Font(None, 36)
        self.score_text = Text("Score: 0", self.font, "green", (0,0))


    def handle_collisions(self):
        collisions = pygame.sprite.spritecollide(
            self.player,
            self.enemies, 
            dokill= False
        )

        if collisions:
            self.audio_manager.dead.play()
            time.sleep(1)
            self.reset()

    def handle_keydown_events(self, event):
        if event.key == pygame.K_LEFT:
            self.player.moving_left = True
        if event.key == pygame.K_RIGHT:
            self.player.moving_right = True
        if event.key == pygame.K_UP:
            self.player.moving_up = True
        if event.key == pygame.K_DOWN:
            self.player.moving_down = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                self.handle_keydown_events(event)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.player.moving_left = False
                if event.key == pygame.K_RIGHT:
                    self.player.moving_right = False
                if event.key == pygame.K_UP:
                    self.player.moving_up = False
                if event.key == pygame.K_DOWN:
                    self.player.moving_down = False

    def randomly_spawn_enemy(self):
        if random.random() < .01:
            #Enemy Spawn
            creep = Creep() # Creates a creep object
            self.enemies.add(creep) # adds the creep to the enemies group
            print(len(self.enemies))

    def draw_screen(self):
        self.screen.fill((0,0,0))
        
        pygame.draw.rect(self.screen, (0, 255, 0), self.player.rect)
        self.enemies.draw(self.screen)

        self.score_text.draw(self.screen)
        #Draws the screen
        pygame.display.flip()

    def run(self):
        while self.running:  
            self.clock.tick(60)
            self.handle_collisions()
            self.handle_events()
            self.randomly_spawn_enemy()
            self.player.update()
            self.enemies.update(self)
            self.draw_screen()

        pygame.quit()


    def reset(self):
        
        self.points = 0
        self.level = 1
        self.player.kill()
        self.player = Player()
        self.player_group = pygame.sprite.GroupSingle(self.player)
        self.score_text.set_text("Score: 0")
        self.enemies.empty()





if __name__ == "__main__":
    game = Game()
    game.run()