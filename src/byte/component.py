

import pygame


class Component(pygame.sprite.Sprite):
    def __init__(self, x, y, image=None, colour="red", size=(40, 60)):
        super().__init__()
        self.x = x
        self.y = y
        self.width = size[0]
        self.height = size[1]
        if image is None:
            image = pygame.Surface(size)
            image.fill(pygame.Color(colour))
        self.image = image
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
        self.mask = pygame.mask.from_surface(self.image)

