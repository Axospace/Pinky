import pygame
import random

WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h
GameOverScreenSize = HEIGHT * 1/2

class Player():
    playerSize = HEIGHT / 15
    outlineSize = playerSize * 19/17
    defaultOutlineSize = playerSize * 19/17
    speed = HEIGHT / 2200 # Speed in terms of display
    speedMultiplier = 1
    display = pygame.display.get_surface() # Gets the active display

    PlayerPng = pygame.image.load("Sprites/Player.png")
    PlayerPng = pygame.transform.scale(PlayerPng, (playerSize, playerSize))
    PlayerDashingPng = pygame.image.load("Sprites/PlayerDashing.png")
    PlayerDashingPng = pygame.transform.scale(PlayerDashingPng, (playerSize, playerSize))
    DashRingPng = pygame.image.load("Sprites/DashRing.png")
    DashRingPng = pygame.transform.scale(DashRingPng, (outlineSize, outlineSize))
    PlayerEyesPng = pygame.image.load("Sprites/PlayerEyes.png")
    PlayerEyesPng = pygame.transform.scale(PlayerEyesPng, (playerSize, playerSize)) # PNG imports and resizes
    normVector = pygame.math.Vector2(0, 0) # Normalised unit vector for the player eyes method
    dashTime = 0
    dashCooldown = 0

    # Basic constructor; takes in position
    def __init__(self, x, y, enemies):
        self.x = x 
        self.y = y # Coords for centre of player image
        self.healthBar = Health(10) # Health Bar object
        self.enemies = enemies # Enemies list

    # Move method - Called every frame to move the player towards the mouse
    def move(self, ms):
        self.checkForDash(ms)
        mx, my = pygame.mouse.get_pos() # Gets the x and y position of the mouse
        dx, dy = (mx - self.x, my - self.y) # Gets the directional change of player position to the mouse position
        playerToMouseVector = pygame.math.Vector2(dx, dy) # Turns dx and dy into a vector
        self.speedMultiplier = 1
        if self.isDashing():
            self.speedMultiplier = 6
        self.normVector = playerToMouseVector.normalize() * ms * self.speed * self.speedMultiplier # Normalises vector and applies speed to it
        if (playerToMouseVector.magnitude() > self.playerSize / 2.3):
            self.x += self.normVector.x
            self.y += self.normVector.y # Applies motion to player in direction

    def getImagePos(self):
        self.centerx = self.x - self.playerSize / 2
        self.centery = self.y - self.playerSize / 2 # Position of the player image to be blitted
        return self.centerx , self.centery

    def setBaseRoom(self, baseRoom):
        self.baseRoom = baseRoom
    
    def checkBulletCollisions(self):
        bulletSize = HEIGHT * 7/255
        spikeSize = HEIGHT / 12

        for enemy in self.baseRoom.data.enemies: # Iterates though enemies
            if hasattr(enemy, "bulletList"):
                for bullet in enemy.bulletList: # Iterates through bullets
                    # Determines whether the centre of the bullet is in the players radius, also whether the player is dashing
                    if bullet.bulletType == "Bullet":
                        if (self.x - (bullet.x + bulletSize / 2)) ** 2 + (self.y - (bullet.y + bulletSize / 2)) ** 2 < (self.playerSize / 2) ** 2 and not self.isDashing(): # Hitbox check
                            self.healthBar.decrease(1) # Calls the health reducer method
                    elif bullet.bulletType == "Spike":
                        if (self.x - (bullet.x + spikeSize / 2)) ** 2 + (self.y - (bullet.y + spikeSize / 2)) ** 2 < (self.playerSize / 2) ** 2 and not self.isDashing() and bullet.state == "Active": # Hitbox and state check
                            self.healthBar.decrease(1) # Calls the health reducer method
                    elif bullet.bulletType == "Cluster":
                        for secondaryBullet in bullet.bullets:
                            if (self.x - (secondaryBullet.x + bulletSize / 2)) ** 2 + (self.y - (secondaryBullet.y + bulletSize / 2)) ** 2 < (self.playerSize / 2) ** 2 and not self.isDashing(): # Hitbox check
                                self.healthBar.decrease(1) # Calls the health reducer method
    
    def getOutlinePos(self):
        self.outlineSize = self.defaultOutlineSize * (1.6 - self.dashTime * 0.01)  # Makes ring bigger as activeness gets closer to 0
        self.centerx = self.outlineX - self.outlineSize / 2
        self.centery = self.outlineY - self.outlineSize / 2
        return self.centerx , self.centery
    
    def getEyePos(self):
        self.centerx = self.x - self.playerSize / 2 + (self.normVector.x * self.playerSize / 50) / self.speedMultiplier
        self.centery = self.y - self.playerSize / 2 + (self.normVector.y * self.playerSize / 50) / self.speedMultiplier
        return self.centerx , self.centery
    
    def getPng(self, type):
        if type == "eyes":
            return self.PlayerEyesPng
        if type == "body":
            if self.isDashing():
                return self.PlayerDashingPng
            return self.PlayerPng # Returns specific image variables
        if type == "ring":
            return pygame.transform.scale(self.DashRingPng, (self.outlineSize, self.outlineSize))
        
    def isDashing(self):
        return (self.dashTime > 0)

    def isAlive(self):
        if self.healthBar.HP > 0:
            return True
        return False

    def killUpdate(self):
        self.healthBar.displayDeathScreen()
    
    def Dash(self):
        if (self.dashCooldown <= 0):
            self.dashCooldown = 280
            self.dashTime = 120
            self.outlineX = self.x
            self.outlineY = self.y
            self.outlineSize = self.defaultOutlineSize * (1.6 - self.dashTime * 0.01)
    
    def checkForDash(self, ms):
        leftButton = pygame.mouse.get_pressed()[0]
        if leftButton:
            self.Dash()
        self.dashCooldown -= ms
        self.dashTime -= ms
        
    def update(self, ms):
        self.move(ms) # Calls move subroutine every frame
        self.baseRoom.wallCollisionCheck()
        self.healthBar.update()
        self.display.blit(self.getPng("body"), self.getImagePos())
        self.display.blit(self.getPng("eyes"), self.getEyePos()) # Displays player 
        self.checkBulletCollisions()
        if self.isDashing():
            self.display.blit(self.getPng("ring"), self.getOutlinePos())

class Health():
    def __init__(self, HP):
        self.HP = HP # Instant HP variable  
        self.maxHP = HP # Max HP for comparisons and percentages
        self.display = pygame.display.get_surface() # Gets display
        self.barpng = pygame.image.load("Sprites/Bar.png") # Gets the image for the health bar outine
        self.barpng = pygame.transform.scale(self.barpng, ((HEIGHT / 128) * 24, (HEIGHT / 128) * 8)) # Resizes
        self.barfillpng = pygame.image.load("Sprites/BarFill.png") # Gets the image for the health bar fill
        self.barfillpng = pygame.transform.scale(self.barfillpng, ((HEIGHT / 128) * 24, (HEIGHT / 128) * 8)) # Resize
        self.GameOverScreen = pygame.image.load("Sprites/GameOverScreen.png")
        self.GameOverScreen = pygame.transform.scale(self.GameOverScreen, (GameOverScreenSize * 4/3, GameOverScreenSize))
        self.Retry = pygame.image.load("Sprites/Retry.png")
        self.Retry = pygame.transform.scale(self.Retry, (GameOverScreenSize / 3, GameOverScreenSize / 4))

    def decrease(self, HP):
        self.HP = self.HP - HP
        if self.HP <= 0: # Checks for death
            pass # death screen
        if self.HP >= 0: # Checks for if player is still alive to resize HP bar's length based on health remaining
            self.barfillpng = pygame.transform.scale(self.barfillpng, ((HEIGHT / 128) * 24 * (self.HP / self.maxHP), (HEIGHT / 128) * 8))
        else:
            self.barfillpng = pygame.transform.scale(self.barfillpng, (0, 0)) # Player has no health left
    
    def displayDeathScreen(self):
        self.display.blit(self.GameOverScreen, ((WIDTH - GameOverScreenSize * 4/3) / 2, (HEIGHT - GameOverScreenSize  * 1.3) / 2))
        self.display.blit(self.Retry, ((WIDTH - GameOverScreenSize / 3) / 2, HEIGHT * 0.62))
        if ((WIDTH - GameOverScreenSize / 3) / 2) < pygame.mouse.get_pos()[0] < ((WIDTH - GameOverScreenSize / 3) / 2 + GameOverScreenSize / 3) and HEIGHT * 0.62 < pygame.mouse.get_pos()[1] < HEIGHT * 0.62 + GameOverScreenSize / 4 and pygame.mouse.get_pressed()[0]: ## Checking if clicked button
            self.HP = self.maxHP
            self.barfillpng = pygame.image.load("Sprites/BarFill.png") # Gets the image for the health bar fill
            self.barfillpng = pygame.transform.scale(self.barfillpng, ((HEIGHT / 128) * 24, (HEIGHT / 128) * 8)) # Resize
            ## Should add code to reset the player position to original once rooms get added 
    
    def update(self):
        self.display.blit(self.barfillpng, (WIDTH * 1/72, HEIGHT * 58/64))
        self.display.blit(self.barpng, (WIDTH * 1/72, HEIGHT * 58/64))