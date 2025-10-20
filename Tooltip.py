import pygame

WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h
MOUSE_HEIGHT = HEIGHT / 12
MOUSE_WIDTH = MOUSE_HEIGHT * 17/20

class RightClickTooltip():
    def __init__(self):
        self.display = pygame.display.get_surface() # Surface to draw stuff onto
        self.blankMouse = pygame.image.load("Sprites/MouseBlank.png") # empty picture of mouse
        self.blankMouse = pygame.transform.scale(self.blankMouse, (MOUSE_WIDTH, MOUSE_HEIGHT))
        self.mouseRightClick = pygame.image.load("Sprites/MouseRight.png") # pic of mue with right click being red
        self.mouseRightClick = pygame.transform.scale(self.mouseRightClick, (MOUSE_WIDTH, MOUSE_HEIGHT))
        self.tickTime = 0 # Timer that is responsible for the timing of mouse flashing animation
    
    def update(self, x, y, ms):
        self.tickTime += ms
        if self.tickTime % 400 > 200:
            self.display.blit(self.blankMouse, (x + MOUSE_HEIGHT * 2/9, y - MOUSE_WIDTH * 3/2))
        else:
            self.display.blit(self.mouseRightClick, (x + MOUSE_HEIGHT * 2/9, y - MOUSE_WIDTH * 3/2))
