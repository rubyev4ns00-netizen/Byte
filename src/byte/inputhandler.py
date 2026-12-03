import pygame


class InputHandler:
    def __init__(self):
        # self.keys_pressed = set()

    # def update(self):
    #     self.keys_pressed.clear()

    # def is_key_pressed(self, key):
    #     return key in self.keys_pressed
        return
    def handle_input(self, pygame, x, y, collision_detected):
        quit_requested = False
        result = (None, None, None, None, None)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit(self)
        #     if event.type == pygame.QUIT:
        #  #       quit_requested = True
        #         return (None, None, pygame.QUIT)

        if collision_detected:
            print("no movement")
            result = (x, y, None, None, None)
        else:
            #movement
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                
                x = x - 5
                print(f"left{x, y}")
            if keys[pygame.K_RIGHT]:
                x =  x + 5
                print(f"right{x, y}")
            if keys[pygame.K_UP]:
                y = y - 5
                print(f"up{x, y}")
            if keys[pygame.K_DOWN]:
                y = y + 5
                print(f"down{x, y}")
                

            mouse_pos = pygame.mouse.get_pos()
            mouse_buttons = pygame.mouse.get_pressed(3)
            print(f"mouse_pos: {mouse_pos}, mouse_buttons: {mouse_buttons}")

            result = (x, y, mouse_pos, mouse_buttons, quit_requested)

        return result
        # event = None
        # print("handle_input got:", repr(x), repr(y))
        # for event in pygame.event.get():
        #     if event.type == pygame.QUIT:
        #         print("handle_input returning:", repr(x), repr(y), repr(event))
        #         return (None, None, pygame.QUIT)


        # # keys = pygame.key.get_pressed()
        # # if keys[pygame.K_LEFT]:
        # #     x = x - 5
        # #     return x, y, pygame.K_LEFT

        # # keys = pygame.key.get_pressed()
        # # if keys[pygame.K_RIGHT]:
        # #     x = x + 5
        # #     return x, y, pygame.K_RIGHT

        # # keys = pygame.key.get_pressed()
        # # if keys[pygame.K_UP]:
        # #     y = y - 5
        # #     return x, y, pygame.K_UP
    
        # keys = pygame.key.get_pressed()
        # if keys[pygame.K_LEFT]:
        #     print(f"key position {x, y}")
        #     x = max(0, x - 5)  # Move left, ensuring x doesn't go below 0

        # if keys[pygame.K_RIGHT]:
        #     print(f"key position {x, y}")
        #     x = min(800, x + 5)  # Move right, ensuring x doesn't go beyond 800

        # if keys[pygame.K_UP]:
        #     print(f"key position {x, y}")
        #     y = max(0, y - 5)  # Move up, ensuring y doesn't go below 0

        # if keys[pygame.K_DOWN]:
        #     print(f"key position {x, y}")
        #     y = min(600, y + 5)  # Move down, ensuring y doesn't go beyond 600

        # mouse_pos = pygame.mouse.get_pos()
        # mouse_buttons = pygame.mouse.get_pressed(3)
        # return x, y, mouse_pos, mouse_buttons, quit_requested
        # #pygame.draw.circle(screen, (y%100, x%50, 100), (x, y), self.radius)