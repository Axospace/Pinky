import pygame
import math
import random
import Tooltip
WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h
KEYSIZE = HEIGHT / 10
KEY_SPACING = HEIGHT / 8



class KeyPuzzle:
    goldKeyPng = pygame.image.load("Sprites/KeyGold.png")
    goldKeyPng = pygame.transform.scale(goldKeyPng, (KEYSIZE, KEYSIZE * 8/15)) # Base image to be imported
    greenKeyPng = pygame.image.load("Sprites/KeyGreen.png")
    greenKeyPng = pygame.transform.scale(greenKeyPng, (KEYSIZE, KEYSIZE * 8/15)) # Base image to be imported

    def __init__(self, keys, player):
        self.display = pygame.display.get_surface() # Base display surface
        self.keyNumber = keys # Number of keys to be made
        self.keys = [] # List of key objects
        self.movesLeft = keys * 4
        self.initialMovesLeft = keys * 4
        self.shuffling = False
        self.player = player
        self.hasLiftedRMB = True
        self.completed = False
        self.tooltip = Tooltip.RightClickTooltip()
        self.createKeys() # Creates the keys to be used in the puzzle
    
    def createKeys(self):
        spacingBetweenKeys = math.radians(360 / self.keyNumber) # Angle calculations for angle between keys
        for n in range(0, self.keyNumber): # Iterates through the number of keys in level
            sineAngle = math.sin(spacingBetweenKeys * n) # The X position based on sine value
            cosineAngle = math.cos(spacingBetweenKeys * n) # The Y position based on cosine value
            if n == 0: # Makes a green key
                self.keys.append(Key(WIDTH / 2 + sineAngle * KEY_SPACING, HEIGHT / 2 + cosineAngle * KEY_SPACING, "Green", self)) 
            else: # Makes a red key
                self.keys.append(Key(WIDTH / 2 + sineAngle * KEY_SPACING, HEIGHT / 2 + cosineAngle * KEY_SPACING, "Red", self)) 
            # Creates a new key and appends it to the list
    
    def complete(self):
        self.completed = True
    
    def reloadScene(self):
        if not self.completed:
            self.movesLeft = self.initialMovesLeft
            self.shuffling = False
    
    def update(self, ms): # Updates main puzzle and subkeys
        if self.completed:
            self.display.blit(self.greenKeyPng, (WIDTH / 2 - KEYSIZE / 2, HEIGHT / 2 - KEYSIZE / 2)) # Blits the green key object
        else:
            self.display.blit(self.goldKeyPng, (WIDTH / 2 - KEYSIZE / 2, HEIGHT / 2 - KEYSIZE / 2)) # Blits the base key object
            for key in self.keys: # iterates through keys
                key.update(ms) # Updates every key in the current key list
            if self.movesLeft > 0 and self.shuffling: # If is in the process of shuffling
                self.keySwap() # Swaps 2 randomly piced keys
            elif self.movesLeft > 0: # If hasnt shuffled before
                self.checkForStartInteraction(ms) # Checks for starting the puzzle
            elif self.movesLeft <= 0:
                self.updateInteractions(ms)
    
    def keySwap(self):
        key1 = random.choice(self.keys)
        key2 = random.choice(self.keys) # Choose 2 keys at random
        if not key1.moving and not key2.moving and key1 != key2: # If they are both not moving and they are different
            key1.move((key2.x, key2.y), 380)
            key2.move((key1.x, key1.y), 380) # Calls move method on keys
            self.movesLeft -= 1
    
    def checkForStartInteraction(self, ms):
        distanceX = self.player.x - WIDTH / 2
        distanceY = self.player.y - HEIGHT / 2 # Distance from centre of screen
        isRightClicking = pygame.mouse.get_pressed()[2] # Check for right click
        if distanceX ** 2 + distanceY ** 2 < KEYSIZE ** 2 and isRightClicking:
            self.shuffling = True # Start to shuffle
            for key in self.keys:
                key.shufflingStarted = True 
        elif distanceX ** 2 + distanceY ** 2 < KEYSIZE ** 2:
            self.tooltip.update(self.player.x, self.player.y, ms)
    
    def updateInteractions(self, ms):
        playerPos = pygame.Vector2(self.player.x, self.player.y) # Stores player pos in vector2
        keyClosest = self.keys[0] # Temporarily assigns a key to be the closest key
        for key in self.keys: # Iterates through all keys and determines whch one is closest to the player
            keyPos = pygame.Vector2(key.x + KEYSIZE / 2, key.y + KEYSIZE * 8/15 / 2) # Stores position as vector2 for easier calculations
            keyClosestPos = pygame.Vector2(keyClosest.x + KEYSIZE / 2, keyClosest.y + KEYSIZE * 8/15 / 2) 
            # Stores position as vector2 for easier calculations
            if (keyPos - playerPos).magnitude() < (keyClosestPos - playerPos).magnitude(): # Position comparison
                keyClosest = key
        keyPos = pygame.Vector2(keyClosest.x + KEYSIZE / 2, keyClosest.y + KEYSIZE * 8/15 / 2)
        if (keyPos - playerPos).magnitude() <= KEYSIZE * 1.5:
            isRightClicking = pygame.mouse.get_pressed()[2] # Check for right click
            if isRightClicking and self.hasLiftedRMB:
                keyClosest.interact() # Blank function for now but will do something (trust me)
                self.keys.remove(keyClosest)
                self.hasLiftedRMB = False # Sets mouse lift
            elif not isRightClicking: # If player has lifted right mouse button
                self.hasLiftedRMB = True # Resets mouse lift
            self.tooltip.update(self.player.x, self.player.y, ms)


class Key:
    greenKeyPng = pygame.image.load("Sprites/KeyGreen.png")
    greenKeyPng = pygame.transform.scale(greenKeyPng, (KEYSIZE, KEYSIZE * 8/15)) # Base key image
    redKeyPng = pygame.image.load("Sprites/KeyRed.png")
    redKeyPng = pygame.transform.scale(redKeyPng, (KEYSIZE, KEYSIZE * 8/15)) # Key image for the red key
    blueKeyPng = pygame.image.load("Sprites/KeyBlue.png")
    blueKeyPng = pygame.transform.scale(blueKeyPng, (KEYSIZE, KEYSIZE * 8/15)) # Key image for the blue key

    def __init__(self, x, y, col, parent):
        self.x = x
        self.y = y # Assigns position variables
        self.display = pygame.display.get_surface() # Gets display object
        self.moving = False
        self.col = col
        self.parent = parent
        self.shufflingStarted = False
        self.moveTimePassed = 0
    
    def move(self, targetCoords, moveTime): # Moves key to different position
        self.targetCoords = targetCoords # Sets the target coordinates for the key to move to
        self.originalCoords = (self.x, self.y) # Stores the original coordinates
        self.moveTime = moveTime # Sets the duration of the move
        self.moveTimePassed = 0 # Tracks how long the key has been moving
        self.moving = True # Indicates new updating method

    def interact(self):
        if self.col == "Red":
            self.parent.player.healthBar.decrease(1)
        elif self.col == "Green":
            self.parent.complete()


    def getKeyImage(self):
        if self.shufflingStarted:
            return self.blueKeyPng
        elif self.col == "Green":
            return self.greenKeyPng
        elif self.col == "Red":
            return self.redKeyPng
    
    def update(self, ms):
        self.moveTimePassed += ms
        if not self.moving:
            self.display.blit(self.getKeyImage(), (self.x - KEYSIZE / 2, self.y - KEYSIZE / 2)) # Blits the image to display as normal
        elif self.moving:
            timePassedNormalised = self.moveTimePassed / self.moveTime # Calculates time passed as a fraction (btween 0 and 1)
            if timePassedNormalised < 1: # If the key hasnt gotten to its target position
                x = self.originalCoords[0] * (1 - timePassedNormalised) + self.targetCoords[0] * timePassedNormalised
                y = self.originalCoords[1] * (1 - timePassedNormalised) + self.targetCoords[1] * timePassedNormalised
                self.display.blit(self.getKeyImage(), (x - KEYSIZE / 2, y - KEYSIZE / 2)) 
                # Blits the key a fraction of the way there
            else: # If the key HAS gotten to its target position
                self.moving = False # Stops moving
                self.x, self.y = self.targetCoords # Sets position to target coordinates
                self.display.blit(self.getKeyImage(), (self.x - KEYSIZE / 2, self.y - KEYSIZE / 2)) # Displays the key

