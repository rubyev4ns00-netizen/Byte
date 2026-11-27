from unittest import result

import pygame
from pygame import sprite
from byte.inputhandler import InputHandler
from pathlib import Path

ASSETS_DIR = Path(__file__).parent  # src/byte/

class Game:
    def __init__(
        self,
        screen_size=(800,600),
        repeat=(300,30),
        radius=5,
        running=True):


        # These are the member variables 
        self.screen_size=screen_size
        self.repeat=repeat
        self.radius=radius
        self.running = running
        self.x = 0
        self.y = 0
        self.spriteposx = 0
        self.spriteposy = 0
        self.mouse_pos = (0, 0)
        self.mouse_buttons = (False, False, False)
        self.collision_detected = False
        self.framerate = 60
        self.ladybug_sprite = None
        self.block_sprite = None
        #self.state = State()
        #self.levels = Level[]
        self.inputhandler = InputHandler()
        #self.renderer = Renderer()
        self.initialise()

    def initialise(self):
        pygame.init()
        pygame.display.init()
        screen = pygame.display.set_mode(self.screen_size)
        pygame.display.set_caption("Byte")
        repeat_pause, repeat_delay = self.repeat
        pygame.key.set_repeat(repeat_pause, repeat_delay)
        sprite = pygame.image.load(ASSETS_DIR / "ladybug.png").convert_alpha()
        sprite = pygame.image.load(ASSETS_DIR / "block.png").convert_alpha()
        sprite = pygame.transform.scale(sprite, (32, 32))
        clock = pygame.time.Clock()
        self.run(clock, screen)

    def tick(self, clock, screen):
      #  result = self.inputhandler.handle_input(pygame, self.x, self.y, self.collision_detected)
        print(result)
        self.x, self.y, self.mouse_pos, self.mouse_buttons, quit_requested = \
        self.inputhandler.handle_input(pygame, self.x, self.y, self.collision_detected)
        self.collision_detection(self.x, self.y, self.spriteposx, self.spriteposy, self.collision_detected)
        if quit_requested:
            self.running = False
        self.render(screen)
        clock.tick(self.framerate)
            
        # x, y, event = self.inputhandler.handle_input(self, self.x, self.y, self.mouse_pos, self.mouse_buttons)
        # result = self.inputhandler.handle_input(self, x, y, self.mouse_pos, self.mouse_buttons)
        # print("tick got:", repr(result))
        # x, y, event = result
        # if event == pygame.QUIT:
        #     self.running = False
        # else:
        #     self.x = x
        #     self.y = y
        # self.render(screen)
        # clock.tick(self.framerate)

    def run(self, clock, screen):
        while self.running:
            self.tick(clock, screen)

        self.exit()

    def exit(self):
        pygame.quit()
        return

    def render(self, screen):
        print("render start:", repr(self.x), repr(self.y))
        if self.ladybug_sprite is None:
            ladybug_sprite = pygame.image.load(ASSETS_DIR / "ladybug.png").convert_alpha()
            self.ladybug_sprite = pygame.transform.scale(ladybug_sprite, (32, 32))
        if self.block_sprite is None:
            block_sprite = pygame.image.load(ASSETS_DIR / "block.png").convert_alpha()
            self.block_sprite = pygame.transform.scale(block_sprite, (32, 32))

        screen.fill((0, 255, 0)) #green
        screen.blit(self.ladybug_sprite, (self.x, self.y))
        screen.blit(self.block_sprite, (self.spriteposx + 50, self.spriteposy + 50))
        screen.blit(self.block_sprite, (self.spriteposx + 100, self.spriteposy + 100))
        pygame.display.flip()

    def collision_detection(self, x, y, spriteposx, spriteposy, collision_detected):

        block_list = [(spriteposx + 50, spriteposy + 50), (spriteposx + 100, spriteposy + 100)]
        for (block_x, block_y) in block_list:
            if (x < block_x + 32 and
                    x + 32 > block_x and
                    y < block_y + 32 and
                    y + 32 > block_y):
                print("Collision detected with block at:", repr(block_x), repr(block_y))
                collision_detected = True
                return collision_detected
        
        # if (x < spriteposx + 32 and
        #         x + 32 > spriteposx and
        #         y < spriteposy + 32 and
        #         y + 32 > spriteposy):
        #     print("Collision detected!")
        #     return True

        # for (block_x, block_y) in [(spriteposx + 100, spriteposy + 100)]:
        #     if (x < block_x + 32 and
        #             x + 32 > block_x and
        #             y < block_y + 32 and
        #             y + 32 > block_y):
        #         print("Collision detected with second block!")
        #         return True


#        return False