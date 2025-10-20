import pygame
import Enemy
import random
import KeyPuzzle
import LightPuzzle
WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h

RIGHT_WALL_BOUND = WIDTH * 31/32
LEFT_WALL_BOUND = WIDTH * 1/32
TOP_WALL_BOUND = HEIGHT * 4/72
BOTTOM_WALL_BOUND = HEIGHT * 68/72
# Defines boundaries where if ou walk through them and there is a hole it will load you into the next room

X_HOLE_BOUND_TOP = HEIGHT * 27/72
X_HOLE_BOUND_BOTTOM = HEIGHT * 45/72
Y_HOLE_BOUND_LEFT = WIDTH * 48/128
Y_HOLE_BOUND_RIGHT = WIDTH * 80/128
# Defines hole bounds where holes start and end on the X and Y axis.
# Used to pardon collisions if a hole exists

COLLISION_BOUND_RIGHT = WIDTH * 61/64
COLLISION_BOUND_LEFT = WIDTH * 3/64
COLLISION_BOUND_TOP = HEIGHT * 6/72
COLLISION_BOUND_BOTTOM = HEIGHT * 66/72
#Colliders for the actual walls 

class BaseRoom():
    rightState = "Wall"
    leftState = "Wall"
    topState = "Wall"
    bottomState = "Wall"

    bottomOutlinePng = pygame.image.load("Sprites/Outlines/BottomOutline.png")
    bottomOutlinePng = pygame.transform.scale(bottomOutlinePng, (WIDTH, HEIGHT * 4/72))
    bottomOutlineHPng = pygame.image.load("Sprites/Outlines/BottomOutlineH.png")
    bottomOutlineHPng = pygame.transform.scale(bottomOutlineHPng, (WIDTH, HEIGHT * 4/72))
    topOutlinePng = pygame.image.load("Sprites/Outlines/TopOutline.png")
    topOutlinePng = pygame.transform.scale(topOutlinePng, (WIDTH, HEIGHT * 4/72))
    topOutlineHPng = pygame.image.load("Sprites/Outlines/TopOutlineH.png")
    topOutlineHPng = pygame.transform.scale(topOutlineHPng, (WIDTH, HEIGHT * 4/72))
    leftOutlinePng = pygame.image.load("Sprites/Outlines/LeftOutline.png")
    leftOutlinePng = pygame.transform.scale(leftOutlinePng, (WIDTH * 4/128, HEIGHT))
    leftOutlineHPng = pygame.image.load("Sprites/Outlines/LeftOutlineH.png")
    leftOutlineHPng = pygame.transform.scale(leftOutlineHPng, (WIDTH * 4/128, HEIGHT))
    rightOutlinePng = pygame.image.load("Sprites/Outlines/RightOutline.png")
    rightOutlinePng = pygame.transform.scale(rightOutlinePng, (WIDTH * 4/128, HEIGHT))
    rightOutlineHPng = pygame.image.load("Sprites/Outlines/RightOutlineH.png")
    rightOutlineHPng = pygame.transform.scale(rightOutlineHPng, (WIDTH * 4/128, HEIGHT))

    PauseScreenImage = pygame.image.load("Sprites/PauseScreen.png")
    PauseScreenImage = pygame.transform.scale(PauseScreenImage, (HEIGHT * 4/6, HEIGHT / 2))
    PlayImage = pygame.image.load("Sprites/Play.png")
    PlayImage = pygame.transform.scale(PlayImage, (HEIGHT / 6, HEIGHT / 8))

    def __init__(self, list, player, updateables, linksH, linksV):
        self.player = player # Reference to player object
        self.player.setBaseRoom(self)
        self.display = pygame.display.get_surface() # Object to draw onto
        self.id = 0
        self.updateables = updateables # List of items to update
        self.linksH = linksH
        self.linksV = linksV
        self.roomList = list
        self.data = self.roomList[0]
        self.changeWallState()
        self.getLoadingScreenImages()
        self.isPaused = False
        self.isLoading = False
        self.loadTimeRemaining = 0

    def getLoadingScreenImages(self): # Loads all state images for loading screen
        self.playerLoadPng = pygame.image.load("Sprites/PlayerLoading/PlayerUnload.png")
        self.playerLoadPng = pygame.transform.scale(self.playerLoadPng, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng2 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad1.png")
        self.playerLoadPng2 = pygame.transform.scale(self.playerLoadPng2, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng3 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad2.png")
        self.playerLoadPng3 = pygame.transform.scale(self.playerLoadPng3, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng4 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad3.png")
        self.playerLoadPng4 = pygame.transform.scale(self.playerLoadPng4, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng5 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad4.png")
        self.playerLoadPng5 = pygame.transform.scale(self.playerLoadPng5, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng6 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad5.png")
        self.playerLoadPng6 = pygame.transform.scale(self.playerLoadPng6, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng7 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad6.png")
        self.playerLoadPng7 = pygame.transform.scale(self.playerLoadPng7, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng8 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad7.png")
        self.playerLoadPng8 = pygame.transform.scale(self.playerLoadPng8, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng9 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad8.png")
        self.playerLoadPng9 = pygame.transform.scale(self.playerLoadPng9, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng10 = pygame.image.load("Sprites/PlayerLoading/PlayerLoad9.png")
        self.playerLoadPng10 = pygame.transform.scale(self.playerLoadPng10, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng11 = pygame.image.load("Sprites/PlayerLoading/PlayerLoaded.png")
        self.playerLoadPng11 = pygame.transform.scale(self.playerLoadPng11, (HEIGHT / 2, HEIGHT / 2))
        self.playerLoadPng12 = pygame.image.load("Sprites/PlayerLoading/PlayerLoadedF.png")
        self.playerLoadPng12 = pygame.transform.scale(self.playerLoadPng12, (HEIGHT / 2, HEIGHT / 2))

    def spawnEnemies(self):
        pass
    
    def changeWallState(self):
        self.rightState = "Wall"
        self.leftState = "Wall"
        self.topState = "Wall"
        self.bottomState = "Wall"
        # Sets initial walls to all be full
        for link in self.linksH:
            if link[0] == self.id:
                self.rightState = "Empty"
            if link[1] == self.id:
                self.leftState = "Empty"
        for link in self.linksV:
            if link[0] == self.id:
                self.topState = "Empty"
            if link[1] == self.id:
                self.bottomState = "Empty" # Sets states to empty if it detects link

    def renderOutline(self): # Function draws the walls in their places
        if self.rightState == "Wall": # Checks if the right wall has a hole or not
            self.display.blit(self.rightOutlinePng, (WIDTH * 124/128, 0))
        else:
            self.display.blit(self.rightOutlineHPng, (WIDTH * 124/128, 0))
        # An image with the H ending indicates a hole, otherwise its a normal wall

        # Process repeated for 3 other directions
        if self.leftState == "Wall": 
            self.display.blit(self.leftOutlinePng, (0, 0))
        else:
            self.display.blit(self.leftOutlineHPng, (0, 0))

        if self.topState == "Wall":
            self.display.blit(self.topOutlinePng, (0, 0))
        else:
            self.display.blit(self.topOutlineHPng, (0, 0))

        if self.bottomState == "Wall":
            self.display.blit(self.bottomOutlinePng, (0, HEIGHT * 68/72))
        else:
            self.display.blit(self.bottomOutlineHPng, (0, HEIGHT * 68/72))
    
    def loadRoomData(self, roomDataToLoad): # Loads the room data of a specifid room
        self.isLoading = True
        self.loadTimeRemaining = 700 # Sets variables to indicate room change
        self.id = roomDataToLoad.getData() # Calls objects getter method
        self.data = roomDataToLoad
        self.changeWallState() # Sets the states of the room walls
        for enemy in self.data.enemies:
            enemy.reloadScene()

    def getRoomAtDirection(self, direction):
        if direction == "Left": # direction can be any of the 4
            for link in self.linksH: # for the whole of the horizontal links list
                if link[1] == self.id: # Compares second element of tuple
                    return link[0] # returns the ID of target room
        # Repeated for the other 3 directions
        if direction == "Right":
            for link in self.linksH:
                if link[0] == self.id:
                    return link[1]
        if direction == "Up":
            for link in self.linksV:
                if link[0] == self.id:
                    return link[1]
        if direction == "Down":
            for link in self.linksV:
                if link[1] == self.id:
                    return link[0]
    
    def repositionPlayerAfterLoad(self, direction):
        if direction == "Left":
            self.player.x = WIDTH * (15/16)
        elif direction == "Right":
            self.player.x = WIDTH * (1/16)
        elif direction == "Up":
            self.player.y = HEIGHT * (15/16)
        elif direction == "Down":
            self.player.y = HEIGHT * (1/16)
    
    def enterRoomToDirection(self, direction):
        idToFind = self.getRoomAtDirection(direction) # Finds ID of target room
        for room in self.roomList: # Iterates through room list to find the target object
            if room.currentID == idToFind:
                self.loadRoomData(room) # Loads found room
                self.repositionPlayerAfterLoad(direction)   
            
    def wallCollisionCheck(self):
        playerX = self.player.x # Players X position
        playerY = self.player.y # Players Y position
        if playerX > RIGHT_WALL_BOUND and X_HOLE_BOUND_TOP < playerY < X_HOLE_BOUND_BOTTOM and self.rightState != "Wall": # If the player is in the right hole
                self.enterRoomToDirection("Right") # Loads room to the right
        elif playerX < LEFT_WALL_BOUND and X_HOLE_BOUND_TOP < playerY < X_HOLE_BOUND_BOTTOM and self.leftState != "Wall": # If the player is in the left hole
                self.enterRoomToDirection("Left") # Loads room to the left
        elif playerY < TOP_WALL_BOUND and Y_HOLE_BOUND_LEFT < playerX < Y_HOLE_BOUND_RIGHT and self.topState != "Wall": # If the player is in the top hole
                self.enterRoomToDirection("Up") # Loads room up
        elif playerY > BOTTOM_WALL_BOUND and Y_HOLE_BOUND_LEFT < playerX < Y_HOLE_BOUND_RIGHT and self.bottomState != "Wall": # If the player is in the bottom hole
                self.enterRoomToDirection("Down") # Loads room down
        else:
            # Checks if player positions are outside playing space. If true then sets respective axis to be within bounds
            if playerX > COLLISION_BOUND_RIGHT and ((playerY < X_HOLE_BOUND_TOP or playerY > X_HOLE_BOUND_BOTTOM) or self.rightState == "Wall"):
                self.player.x = COLLISION_BOUND_RIGHT
            # Repeats for other 3 directions
            if playerX < COLLISION_BOUND_LEFT and ((playerY < X_HOLE_BOUND_TOP or playerY > X_HOLE_BOUND_BOTTOM) or self.leftState == "Wall"):
                self.player.x = COLLISION_BOUND_LEFT
            if playerY > COLLISION_BOUND_BOTTOM and ((playerX < Y_HOLE_BOUND_LEFT or playerX > Y_HOLE_BOUND_RIGHT) or self.bottomState == "Wall"):
                self.player.y = COLLISION_BOUND_BOTTOM
            if playerY < COLLISION_BOUND_TOP and ((playerX <Y_HOLE_BOUND_LEFT or playerX > Y_HOLE_BOUND_RIGHT) or self.topState == "Wall"):
                self.player.y = COLLISION_BOUND_TOP
    
    def checkIfTriggeredPause(self):
        keys = pygame.key.get_pressed() # List of all pressed keys
        if keys[pygame.K_ESCAPE]: # Checks if escape is in the list
            self.isPaused = True # Flags as paused
    
    def showPauseScreen(self):
        self.display.blit(self.PauseScreenImage, ((WIDTH - HEIGHT * 2/3) / 2, (HEIGHT * 0.35) / 2))
        self.display.blit(self.PlayImage, ((WIDTH - (HEIGHT / 2) / 3) / 2, HEIGHT * 0.62))
    
    def checkForUnpause(self):
        if ((WIDTH - (HEIGHT / 2) / 3) / 2) < pygame.mouse.get_pos()[0] < ((WIDTH - (HEIGHT / 2) / 3) / 2 + (HEIGHT / 2) / 3) and HEIGHT * 0.62 < pygame.mouse.get_pos()[1] < HEIGHT * 0.62 + (HEIGHT / 2) / 4 and pygame.mouse.get_pressed()[0]: ## Checking if clicked button
            self.isPaused = False
    
    def mainUpdate(self, ms):
        self.renderOutline() # Shows the wals 
        self.checkIfTriggeredPause() # Checks if pressed esc
        if not self.isPaused: # Standard execution
            if self.player.isAlive():
                for object in self.updateables:
                    object.update(ms)
                for enemy in self.data.enemies:
                    enemy.update(ms)
            else: # eg if the player is dead
                self.player.killUpdate() # Draws the death screen
        else: # On pause execution, everythings the same but passed an 0ms delay
            if self.player.isAlive():
                for object in self.updateables:
                    object.update(0) # Update is called with an 0ms delay (no time has passed)
                for enemy in self.data.enemies:
                    enemy.update(0)
            else: # if the player is dead
                self.player.killUpdate() # Draws the death screen again
            self.showPauseScreen() # Pause is always called last so the screen is on top
            self.checkForUnpause()

    
    def drawLoadScreen(self, ms):
        # Chain of if else statements to check which image to draw
        if self.loadTimeRemaining > 700 * 12/13:
            self.display.blit(self.playerLoadPng, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 11/13:
            self.display.blit(self.playerLoadPng2, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 10/13:
            self.display.blit(self.playerLoadPng3, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 9/13:
            self.display.blit(self.playerLoadPng4, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 8/13:
            self.display.blit(self.playerLoadPng5, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 7/13:
            self.display.blit(self.playerLoadPng6, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 1000 * 6/13:
            self.display.blit(self.playerLoadPng7, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 5/13:
            self.display.blit(self.playerLoadPng8, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 4/13:
            self.display.blit(self.playerLoadPng9, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 3/13:
            self.display.blit(self.playerLoadPng10, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 2/13:
            self.display.blit(self.playerLoadPng11, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        elif self.loadTimeRemaining > 700 * 1/13:
            self.display.blit(self.playerLoadPng12, (WIDTH / 2 - HEIGHT / 4, HEIGHT / 4))
        else: # If the timer reaches 0 the time is up and loading is set to false
            self.isLoading = False
        self.loadTimeRemaining -= ms # Decrement the timer

    def update(self, ms):
        self.display.fill((5, 5, 25)) # Clears the screen
        if not self.isLoading:
            self.mainUpdate(ms) # Updates screen as normal
        else:
            self.drawLoadScreen(ms) # Draws loading screen

class roomDataContainer():
    def __init__(self, id, enemies, coords):
        self.currentID = id # Number
        self.enemies = enemies
        self.coords = coords
    
    def getData(self):
        return self.currentID # Returns everything