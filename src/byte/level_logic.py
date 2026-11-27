class LevelLogic:
    def __init__(
        self):

        print("new level logic")
        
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