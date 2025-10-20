import pygame
import math
import random
import Tooltip

WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h
MIRROR_SIZE = HEIGHT / 10
LIGHT_SIZE = HEIGHT / 50
SOURCESIZE = (HEIGHT / 10, HEIGHT / 10 * (8/10))
RECIEVERSIZE = (HEIGHT / 10 * (1/8), HEIGHT / 10)

X_WALL_LEFT_BOUND = WIDTH * 1/16
X_HOLE_LEFT_BOUND = WIDTH * 40/128
X_HOLE_RIGHT_BOUND = WIDTH * 88/128
X_WALL_RIGHT_BOUND = WIDTH * 15/16

Y_WALL_TOP_BOUND = HEIGHT * 1/16
Y_HOLE_TOP_BOUND = HEIGHT * 23/72
Y_HOLE_BOTTOM_BOUND = HEIGHT * 48/72
Y_WALL_BOTTOM_BOUND = HEIGHT * 15/16

class LightPuzzle():
    def __init__(self, player, nOfMirrors):
        self.player = player # Reference to player object
        self.lightList = [] # Handling multiple light objects
        self.source = LightSource(random.choice(["x", "y"]), random.random(), self) # Light source
        self.rec = Reciever(random.random(), nOfMirrors, self) # Reciever
        self.completed = False
        self.mirrorList = self.getMirrorList(nOfMirrors) # Used for handling multiple mirrors

    def reloadScene(self):
        pass
    
    def getMirrorList(self, num):
        if num > 14:
            num = 14 # Sets to upper bound if above
        isRayHorizontal = False # Variable to keep track of what direction light will go
        if self.source.wall == "x": # Checks which wall the source is on
            isRayHorizontal = True

        if num <= 1: # Gen if theres only 1 mirror
            if isRayHorizontal:
                return [Mirror(self.source.position.x, self.rec.position.y + RECIEVERSIZE[1] / 2, self.player)]
            else:
                return [Mirror(self.rec.position.x + RECIEVERSIZE[1] / 2, self.source.position.y, self.player)]
            
        else: # Gen if there are more than 1 mirrors
            list = []
            lastMirrorsPosition = [self.source.position.x, self.source.position.y]
            while num > 1: # Generating all mirrors except the last one
                if isRayHorizontal: # Create mirror along horizontal axis
                    ypos = lastMirrorsPosition[1]
                    while lastMirrorsPosition[1] - 100 < ypos and ypos < lastMirrorsPosition[1] + 100:
                        ypos = random.randint(int(HEIGHT * (1/10)), int(HEIGHT * (9/10)))
                    position = [lastMirrorsPosition[0], ypos]
                    list.append(Mirror(position[0], position[1], self.player))
                else: # Create mirror along vertical axis
                    xpos = lastMirrorsPosition[0]
                    while lastMirrorsPosition[0] - 100 < xpos and xpos < lastMirrorsPosition[0] + 100:
                        xpos = random.randint(int(HEIGHT * (1/10)), int(HEIGHT * (9/10)))
                    position = [xpos, lastMirrorsPosition[1]]
                    list.append(Mirror(position[0], position[1], self.player))
                lastMirrorsPosition = position
                isRayHorizontal = not isRayHorizontal
                num -= 1
            # Generating the last mirror
            if isRayHorizontal: # Create mirror along horizontal axis
                position = [lastMirrorsPosition[0], self.rec.position.y + RECIEVERSIZE[1]]
                list.append(Mirror(position[0], position[1], self.player))
            else: # Create mirror along vertical axis
                position = [self.rec.position.x + RECIEVERSIZE[1] / 2, lastMirrorsPosition[1]]
                list.append(Mirror(position[0], position[1], self.player))
            lastMirrorsPosition = position
        
        return list

    def complete(self):
        self.completed = True
    
    def update(self, ms):
        if not self.completed:
            for mirror in self.mirrorList: # Iterates through every mirror
                mirror.update(ms)
            for light in self.lightList: # Iterates through every light
                for mirror in self.mirrorList:
                    distanceBetween = (light.pos - mirror.position).magnitude()
                    if distanceBetween <= MIRROR_SIZE / 2: # If light particle hit mirror
                        light.reflect(mirror.angleRotated)
                light.update(ms) 
            self.source.update()
            self.rec.update()

class Mirror():
    def __init__(self, x, y, player):
        self.position = pygame.Vector2(x, y) # Position vector of whee to blit the image
        self.display = pygame.display.get_surface() # Display surf
        self.angleRotated = 45 # Keeps track of rotation
        self.mirrorImage = pygame.image.load("Sprites/Mirror.png") # Image for the mirror
        self.mirrorImage = pygame.transform.scale(self.mirrorImage, (MIRROR_SIZE, MIRROR_SIZE))
        self.hasLiftedRMB = True
        self.player = player
        self.tooltip = Tooltip.RightClickTooltip()
    
    def rotate(self):
        self.angleRotated += 90
        self.hasLiftedRMB = False # Resets right click
    
    def update(self, ms):
        isRightClicking = pygame.mouse.get_pressed()[2]
        playerPos = pygame.Vector2(self.player.x, self.player.y) # Position of player
        if isRightClicking and (self.position - playerPos).magnitude() <= MIRROR_SIZE * 2 and self.hasLiftedRMB:
            self.rotate() # Rotates the mirror (interaction)
        elif (self.position - playerPos).magnitude() <= MIRROR_SIZE * 2:
            self.tooltip.update(self.player.x, self.player.y, ms) # Displays right click tooltip
        if not isRightClicking:
            self.hasLiftedRMB = True # Resets right click
        mirrorRotated = pygame.transform.rotate(self.mirrorImage, self.angleRotated) # Rotated image
        mirrorImageSize = mirrorRotated.get_size() # Gets size of transformed image
        self.display.blit(mirrorRotated, (self.position.x - mirrorImageSize[0] / 2, 
                                          self.position.y - mirrorImageSize[1] / 2)) # Draws rotated mirror image to display
    
class Light():
    def __init__(self, x, y, velocity):
        self.pos = pygame.Vector2(x, y) # Position of the partice on screen
        self.vel = velocity # Direction in which the particle is moving in
        self.display = pygame.display.get_surface()
        self.image = pygame.image.load("Sprites/Light.png") # Image for the mirror
        self.image = pygame.transform.scale(self.image, (LIGHT_SIZE, LIGHT_SIZE))
        self.angle = 0
        self.reflectCooldown = 0
    
    def reflect(self, deg):
        if self.reflectCooldown <= 0: # If enough time has passed since last reflection
            if self.vel.x == 0: # Particle heading along Y direction
                if deg % 180 == 45: # If about to turn left
                    self.vel = pygame.Vector2(self.vel.y, 0) # Apply turn velocity left
                if deg % 180 == 135: # If about to turn right
                    self.vel = pygame.Vector2(-self.vel.y, 0) # Apply turn velocity right
            elif self.vel.y == 0: # Particle heading along X direction
                if deg % 180 == 45: # If about to turn down
                    self.vel = pygame.Vector2(0, self.vel.x) # Apply turn velocity down
                if deg % 180 == 135: # If about to turn upwards
                    self.vel = pygame.Vector2(0, -self.vel.x) # Apply turn velocity up
            self.reflectCooldown = 80 # Set cooldown as to not have multiple reflections
    
    def update(self, ms):
        self.pos += pygame.Vector2(self.vel[0] * ms, self.vel[1] * ms) # Increase pos by velocity
        self.display.blit(self.image, (self.pos)) # blits image to display
        self.reflectCooldown -= ms

class LightSource():
    def __init__(self, wallaxis, fraction, parent):
        self.position = self.setPos(wallaxis, fraction)
        self.wall = wallaxis
        self.display = pygame.display.get_surface()
        self.image = pygame.image.load("Sprites/LightSource.png")
        self.image = pygame.transform.scale(self.image, SOURCESIZE)
        self.parent = parent
        if wallaxis == "y":
            self.image = pygame.transform.rotate(self.image, 90)
    
    def setPos(self, wallaxis, fraction):

        # Positioning works by selecting a wall for the source to be on
        # wallaxis takes in 'x' or 'y' and is the wall that corresponds to the axis
        # pos takes in a float from 0 to 1 and is the percentage distance along that wall to spawn emitter

        if wallaxis == "x":
            yCoord = HEIGHT * (1/18) # Upper wall bound
            if 0 <= fraction and fraction <= 0.5:
                bounds = [X_WALL_LEFT_BOUND, X_HOLE_LEFT_BOUND]
                fraction = fraction * 2
            elif 0.5 <= fraction and fraction <= 1:
                bounds = [X_HOLE_RIGHT_BOUND, X_WALL_RIGHT_BOUND]
                fraction = -1 + fraction * 2 
            xCoord = bounds[0] + (bounds[1] - bounds[0]) * fraction # Sets position along the wall

        elif wallaxis == "y":
            xCoord = WIDTH * (1/32) # Left wall bound
            if 0 <= fraction and fraction <= 0.5:
                bounds = [Y_WALL_TOP_BOUND, Y_HOLE_TOP_BOUND]
                fraction = fraction * 2
            elif 0.5 <= fraction and fraction <= 1:
                bounds = [Y_HOLE_BOTTOM_BOUND, Y_WALL_BOTTOM_BOUND]
                fraction = -1 + fraction * 2 
            yCoord = bounds[0] + (bounds[1] - bounds[0]) * fraction # Sets position along the wall
        
        return pygame.Vector2(xCoord, yCoord) # Returns coordinate set
    
    # Time to light exp. 
    def update(self):
        self.display.blit(self.image, self.position)
        if self.wall == "x": # Creating light particles along a specific axis
            self.parent.lightList.append(Light(self.position.x + SOURCESIZE[0] / 2 - LIGHT_SIZE / 2, self.position.y, pygame.Vector2(0, 1)))
        elif self.wall == "y":
            self.parent.lightList.append(Light(self.position.x, self.position.y + SOURCESIZE[1] / 2 - LIGHT_SIZE / 2, pygame.Vector2(1, 0)))

class Reciever():
    def __init__(self, fraction, n, parent):
        if parent.source.wall == "x":
            if n % 2 == 0: # If even amount of mirrors
                wallaxis = "x"
            else: # If odd amount of mirrors
                wallaxis = "y"
        elif parent.source.wall == "y":
            if n % 2 == 0: # If even amount of mirrors
                wallaxis = "y"
            else: # If odd amount of mirrors
                wallaxis = "x"
        self.position = self.setPos(wallaxis, fraction)
        self.wall = wallaxis
        self.display = pygame.display.get_surface()
        self.image = pygame.image.load("Sprites/Absorbent.png") 
        self.image = pygame.transform.scale(self.image, RECIEVERSIZE)
        self.parent = parent
        if wallaxis == "x":
            self.image = pygame.transform.rotate(self.image, 90)


    def setPos(self, wallaxis, fraction):

        # Positioning works by selecting a wall for the source to be on
        # wallaxis takes in 'x' or 'y' and is the wall that corresponds to the axis
        # pos takes in a float from 0 to 1 and is the percentage distance along that wall to spawn emitter

        if wallaxis == "x":
            yCoord = HEIGHT * (17/18) - RECIEVERSIZE[0] # Upper wall bound
            if 0 <= fraction and fraction <= 0.5:
                bounds = [X_WALL_LEFT_BOUND, X_HOLE_LEFT_BOUND* (9/10)]
                fraction = fraction * 2
            elif 0.5 <= fraction and fraction <= 1:
                bounds = [X_HOLE_RIGHT_BOUND, X_WALL_RIGHT_BOUND* (9/10)]
                fraction = -1 + fraction * 2 
            xCoord = bounds[0] + (bounds[1] - bounds[0]) * fraction # Sets position along the wall

        elif wallaxis == "y":
            xCoord = WIDTH * (31/32) - RECIEVERSIZE[0] # Left wall bound
            if 0 <= fraction and fraction <= 0.5:
                bounds = [Y_WALL_TOP_BOUND, Y_HOLE_TOP_BOUND * (9/10)]
                fraction = fraction * 2
            elif 0.5 <= fraction and fraction <= 1:
                bounds = [Y_HOLE_BOTTOM_BOUND, Y_WALL_BOTTOM_BOUND * (9/10)]
                fraction = -1 + fraction * 2 
            yCoord = bounds[0] + (bounds[1] - bounds[0]) * fraction # Sets position along the wall
        
        return pygame.Vector2(xCoord, yCoord) # Returns coordinate set
    

    def update(self):
        self.display.blit(self.image, self.position)
        for part in self.parent.lightList:
            selfrect = pygame.Rect((self.position), (RECIEVERSIZE))
            partrect = pygame.Rect((part.pos), (LIGHT_SIZE, LIGHT_SIZE))
            if selfrect.colliderect(partrect):
                self.parent.complete()
        