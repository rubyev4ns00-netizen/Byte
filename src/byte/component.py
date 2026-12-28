

import pygame


class Component(pygame.sprite.Sprite):
    def __init__(self, x, y, image=None, colour="red", size=(40, 60)):
        super().__init__()
        if image is None:
            image = pygame.Surface(size)
            image.fill(pygame.Color(colour))
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y), size=size)
        # self.rect.width = size[0]
        # self.rect.height = size[1]
        self.mask = pygame.mask.from_surface(self.image)
        # self.image = pygame.transform.scale(self.image, (self.rect.width, self.rect.height))


