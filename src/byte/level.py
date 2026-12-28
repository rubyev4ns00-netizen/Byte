from byte.level_logic import LevelLogic
from byte.component import Component
import pygame
from pathlib import Path
ASSETS_DIR = Path(__file__).parent  # src/byte/


class Level:
    def __init__(
        self):
        print("new level")
        self.level_logic = LevelLogic()
        self.x = 0
        self.y = 0
        pygame.init()
        pygame.display.init()

        self.player = Component(
            self.x,
            self.y,
            pygame.image.load(ASSETS_DIR / "ladybug.png").convert_alpha(),
            colour="blue",
            size=(64, 64))
        self.block1 = Component(50, 50, pygame.image.load(ASSETS_DIR / "block.png").convert_alpha(), colour="blue", size=(32, 32))
        self.block2 = Component(100, 100, pygame.image.load(ASSETS_DIR / "block.png").convert_alpha(), colour="blue", size=(32, 32))


