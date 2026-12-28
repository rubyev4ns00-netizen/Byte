from unittest import result

import pygame
from pygame import sprite, Rect
from byte.inputhandler import InputHandler
from byte.level import Level
from byte.level_logic import LevelLogic
from byte.component import Component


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
        # self.player_x = 0
        # self.player_y = 0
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
        self.level = None
        self.initialise()

    def initialise(self):
        pygame.init()
        pygame.display.init()
        screen = pygame.display.set_mode(self.screen_size)
        pygame.display.set_caption("Byte")
        repeat_pause, repeat_delay = self.repeat
        pygame.key.set_repeat(repeat_pause, repeat_delay)
        # initialise levels
        self.level = Level()
        self.player_previous_rect = self.level.player.rect.copy()
        clock = pygame.time.Clock()
        self.run(clock, screen)

    def tick(self, clock, screen):
#        print(f"tick x={self.player_x}, y={self.player_y}\n", self.player_x, self.player_y)
#        self.player_x, self.player_y, self.mouse_pos, self.mouse_buttons, quit_requested = \
        x, y, mouse_pos, mouse_buttons, quit_requested = self.inputhandler.handle_input(pygame)        

        if not self.level.level_logic.collide(
            self.level.player,
            self.level.block1):
            self.level.player.rect.x += x
            self.level.player.rect.y += y
            self.player_previous_rect = self.level.player.rect.copy()
        else:
            self.level.player.rect = self.player_previous_rect
#        self.collision_detected = self.level.level_logic.collision_detection(self.player_x, self.player_y, self.level.spriteposx, self.level.spriteposy)
        self.render(screen)
        clock.tick(self.framerate)
            
        # x, y, event = self.inputhandler.handle_input(self, self.player_x, self.player_y, self.mouse_pos, self.mouse_buttons)
        # result = self.inputhandler.handle_input(self, x, y, self.mouse_pos, self.mouse_buttons)
        # print("tick got:", repr(result))
        # x, y, event = result
        # if event == pygame.QUIT:
        #     self.running = False
        # else:
        #     self.player_x = x
        #     self.player_y = y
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
        print("render start:", repr(self.level.player.rect.x), repr(self.level.player.rect.y))
        screen.fill((0, 255, 0)) #green
        screen.blit(self.level.player.image, (self.level.player.rect.x, self.level.player.rect.y))
        screen.blit(self.level.block1.image, (self.level.block1.rect.x, self.level.block1.rect.y))
        screen.blit(self.level.block2.image, (self.level.block2.rect.x, self.level.block2.rect.y))
        pygame.display.flip()