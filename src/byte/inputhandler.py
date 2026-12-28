import pygame


class InputHandler:
    def __init__(self):
        return

    def handle_input(self, pygame):
        quit_requested = False
        x, y = 0, 0
        result = (x, y, None, None, None)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(self)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                x = -5
                print(f"left{x, y}")
            if keys[pygame.K_RIGHT]:
                x = +5
                print(f"right{x, y}")
            if keys[pygame.K_UP]:
                y = -5
                print(f"up{x, y}")
            if keys[pygame.K_DOWN]:
                y = +5
                print(f"down{x, y}")

            mouse_pos = pygame.mouse.get_pos()
            mouse_buttons = pygame.mouse.get_pressed(3)
            print(f"mouse_pos: {mouse_pos}, mouse_buttons: {mouse_buttons}")

            result = (x, y, mouse_pos, mouse_buttons, quit_requested)

        return result