from byte import component, player
from pygame import Rect
from pygame import sprite
import pygame


class LevelLogic:
    def __init__(
        self):

        print("new level logic")
    def collide(self, player, component):
        return pygame.sprite.collide_mask(player, component) is not None
    # def collide(self, player: Rect, component: Rect) -> bool:
    #     return player.colliderect(component) and pygame.sprite.collide_mask(player, component)

    def collision_detection(self, spriteposx, spriteposy, block_list):
        block_list = [(spriteposx + 50, spriteposy + 50)]
        return block_list
        # , (spriteposx + 100, spriteposy + 100)

    #     left_right = False
    #     up_down = False

    #     for (block_x, block_y) in block_list: # detects collision if sprite is anywhere over
    #         # (50, 50) instead of just isolating the block 
    def collision_detection_right(self, x, block_list):
        for(block_x) in block_list:
            if (x < block_x + 32):
                print("Collision detected RIGHT ")
                return True

    def collision_detection_left(self, x, block_list): 
        for(block_x) in block_list: 
            if (x + 32 > block_x):
                print("Collision detected LEFT ")
                return True

    def collision_detection_up(self, y, block_list):
        for(block_y) in block_list:
            if (y < block_y +32):
                print("Collision detected UP ")
                return True

    def collision_detection_down(self, y, block_list):
        for(block_y) in block_list:
            if (y + 32 > block_y):
                print("Collision detected DOWN ")
                return True



            # if up and down and left and right == False:
            #     print ("COLLISION")

            
            
                # return left_right
            # if (y < block_y + 32 and y + 32 > block_y):
            #     print("Collision detected UP DOWN")
            #     up_down = True
            #     print(up_down, "up down collision")
            #     return up_down

            # if left_right == up_down:
            #     print("COLLISION")
            #     return True 
            # else:
            #     print("NO COLLISION")
            #     return False

#        for (block_x, block_y) in block_list:
#            if (x < block_x + 32 and
#                x + 32 > block_x and
#                y < block_y + 32 and
#                y + 32 > block_y):
#                print("Collision detected with block at:", repr(block_x), repr(block_y))
#                return True 
#.                or (x > block_x + 32 and y > block_y + 32)

            