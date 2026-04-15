import pygame

class AudioManager:
    def __init__(self):
        pygame.mixer.init()

        pygame.mixer.music.load(r"assets\sounds\music.mp3")
        pygame.mixer.music.set_volume(0.1)
        pygame.mixer.music.play(-1) # Loop forever pygame.mixer.music.play(2) would loop twice


        self.point = pygame.mixer.Sound("assets/sounds/point.mp3")
        self.point.set_volume(.2)

        self.dead = pygame.mixer.Sound("assets/sounds/dead.mp3")
        self.dead.set_volume(.4)

        