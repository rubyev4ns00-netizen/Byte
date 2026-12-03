class LevelLogic:
    def __init__(
        self):

        print("new level logic")

    def collision_detection(self, x, y, spriteposx, spriteposy):
        block_list = [(spriteposx + 50, spriteposy + 50)]
        # , (spriteposx + 100, spriteposy + 100)

        left_right = False
        up_down = False

        for (block_x, block_y) in block_list: # detects collision if sprite is anywhere over
            # (50, 50) instead of just isolating the block 
            if (x < block_x + 32):
                print("Collision detected RIGHT ")
                right = True
                print(right)
                
            if (x + 32 > block_x):
                print("Collision detected LEFT ")
                left = True
                print(left)

            if (y < block_y +32):
                print("Collision detected UP ")
                up = True
                print(up)

            if (y + 32 > block_y):
                print("Collision detected DOWN ")
                down = True
                print(down)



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

            