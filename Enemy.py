import pygame
import math
import random

WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h
playerSize = HEIGHT / 15



class Enemy():
    def __init__(self, x, y, idleLife, shootingLife, player, deathSound):
        self.x = x
        self.y = y # Position Arguments
        self.defaultIdleLife = idleLife
        self.defaultShootingLife = shootingLife
        self.iLife = idleLife * random.randrange(80, 120) / 100 # Time the enemy is active for where they wont shoot
        self.sLife = shootingLife * random.randrange(80, 120) / 100 # Time the enemy is active for when they will shoot you
        self.display = pygame.display.get_surface() # Gets the active display
        self.player = player # Reference to the player object
        self.living = True # Used for murder
        self.WIDTH = pygame.display.Info().current_w; self.HEIGHT = pygame.display.Info().current_h
        self.deathSound = deathSound
        self.bulletList = []
    
    def kill(self):
        self.living = False # Means the enemy doesnt get updated
        for n in range(0, 12):
            vector = pygame.math.Vector2(math.sin(math.radians(n * 30)), math.cos(math.radians(n * 30))) # Circular shape
            bullet = Bullet(self.x + playerSize / 2 - playerSize * 7/34, self.y + playerSize / 2 - playerSize * 7/34, self.player, vector, 0.5)
            self.bulletList.append(bullet) # Creates the bullet in above line and assigns it to bullet manager

    def fire(self):
        pass
    
    def reloadScene(self):
        self.bulletList = []
        self.iLife = self.defaultIdleLife * random.randrange(80, 120) / 100 # Time the enemy is active for where they wont shoot
        self.sLife = self.defaultShootingLife * random.randrange(80, 120) / 100 # Time the enemy is active for when they will shoot you

    def playDeathSound(self):
        pass
        # self.deathSound.play() # Plays the audio file

    def update(self, ms):
        if self.living:
            self.ms = ms
            self.display.blit(self.basepng, (self.x, self.y))
            if self.iLife < 0 and self.sLife > 0: # Behaviour decidions to when to switch states
                self.fire()
            elif self.sLife <= 0: # Change state to dead decision
                self.kill()
                self.playDeathSound()
            self.sLife -= ms
            self.iLife -= ms

class Bloop (Enemy):
    shootCooldown = 0

    def __init__(self, x, y, idleLife, shootingLife, player):
        deathSoundb = pygame.mixer.Sound("Audios/Explosion.wav")
        super().__init__(x, y, idleLife, shootingLife, player, deathSoundb) # Calls base constructor of superclass
        self.basepng = pygame.image.load("Sprites/Bloop.png") # Assigns basepng var, used in superclass for blit operations
        self.basepng = pygame.transform.scale(self.basepng, (self.HEIGHT / 15, self.HEIGHT / 15))
        
    def fire(self):
        if self.shootCooldown <= 0: # Checks if ready to fire
                bullet = Bullet(self.x + playerSize / 2 - playerSize * 7/34, self.y + playerSize / 2 - playerSize * 7/34, self.player, -1, 1)       
                self.bulletList.append(bullet) # Adds bullet to bullet list. Line on top instantiates bullet
                self.shootCooldown = 400 # Resets cooldown timer
        else:
            self.shootCooldown -= self.ms  # Shooting cooldown is decreased by ms 
        self.sLife -= self.ms / 1000 # Decreases overall lifetime of enemy
    
    def update(self, ms):
        super().update(ms) # update method from superclass
        for bullet in self.bulletList:
            bullet.update(ms) # Updates every bullet in bulletlist

class TriangleGuy (Enemy):
    shootCooldown = 0

    def __init__(self, x, y, idleLife, shootingLife, player):
        deathSoundb = pygame.mixer.Sound("Audios/Explosion.wav")
        super().__init__(x, y, idleLife, shootingLife, player, deathSoundb) # Calls base constructor of superclass
        self.basepng = pygame.image.load("Sprites/TriangleGuy.png") # Assigns basepng var, used in superclass for blit operations
        self.basepng = pygame.transform.scale(self.basepng, (self.HEIGHT / 15, self.HEIGHT / 15))
        
    def fire(self):
        if self.shootCooldown <= 0: # Checks if ready to fire
                bullet = triangleBulletCluster(self.x + playerSize / 2 - playerSize * 7/34, self.y + playerSize / 2 - playerSize * 7/34, self.player, 1)       
                self.bulletList.append(bullet) # Adds bullet to bullet list. Line on top instantiates bullet
                self.shootCooldown = 1000 # Resets cooldown timer
        else:
            self.shootCooldown -= self.ms  # Shooting cooldown is decreased by ms 
        self.sLife -= self.ms / 1000 # Decreases overall lifetime of enemy

    def kill(self):
        self.living = False # Means the enemy doesnt get updated
        for n in range(0, 12):
            vector = pygame.math.Vector2(math.sin(math.radians(n * 30)), math.cos(math.radians(n * 30))) # Circular shape
            bullet = Bullet(self.x + playerSize / 2 - playerSize * 7/34, self.y + playerSize / 2 - playerSize * 7/34, self.player, vector, 0.5, "yellow")
            self.bulletList.append(bullet) # Creates the bullet in above line and assigns it to bullet manager
    
    def update(self, ms):
        super().update(ms) # update method from superclass
        for bullet in self.bulletList:
            bullet.update(ms) # Updates every bullet in bulletlist

class SpikeWizard(Enemy):
    shootCooldown = 0

    def __init__(self, x, y, idleLife, shootingLife, player):
        deathSoundb = pygame.mixer.Sound("Audios/WizardDeathSound.mp3")
        super().__init__(x, y, idleLife, shootingLife, player, deathSoundb) # Calls base constructor of superclass
        self.basepng = pygame.image.load("Sprites/SpikeWizard.png") # Assigns basepng var, used in superclass for blit operations
        self.basepng = pygame.transform.scale(self.basepng, (self.HEIGHT / 15, self.HEIGHT / 15))
    
    def fire(self):
        if self.shootCooldown <= 0: # Checks if ready to fire
                spike = Spike(self.player) # Creates a new spike object
                self.bulletList.append(spike) # Adds spike to bullet list (line on top instantiates it)
                self.shootCooldown = 200 # Resets cooldown timer
        else:
            self.shootCooldown -= self.ms  # Shooting cooldown is decreased by ms 
        self.sLife -= self.ms / 1000 # Decreases overall lifetime of enemy
    
    def update(self, ms):
        super().update(ms) # update method from superclass
        for bullet in self.bulletList:
            bullet.update(ms) # Updates every bullet in bulletlist

class triangleBulletCluster: # Class that manages construct of bullets
    BULLET_DISPLACEMENT = HEIGHT / 12

    def __init__(self, x, y, player, speed): # When passed as -1, the vect instead becomes the player
        self.x = x
        self.y = y # Position assignment
        self.display = pygame.display.get_surface() # Display assignment
        self.speed = speed # Speed variable assign
        self.vect = pygame.math.Vector2(player.x - self.x, player.y - self.y) # Vector assignment
        self.player = player # Player assignment
        self.bulletType = "Cluster" # Used for collisions
        self.bullets = [] # List of bullets to be used 
        self.constructBullets() # Instantiates all bullets to be used 
    
    def constructBullets(self):
        for n in range (0, 15): # For loop to iterate through making bullets
            angleSin = math.sin(math.radians(n * 24)) # Angle calculations
            angleCos = math.cos(math.radians(n * 24)) # Angle calculations
            bullet = Bullet((self.x + angleSin * self.BULLET_DISPLACEMENT), (self.y + angleCos * self.BULLET_DISPLACEMENT), self.player, self.vect, self.speed, "yellow")
            # Creates the bullet using previously saved parameters
            self.bullets.append(bullet) # Adds bullet to list
    
    def update(self, ms): # Called every frame
        for bullet in self.bullets:
            bullet.update(ms) # Iterates through all bullets and updates them

class Bullet():
    bulletPng = pygame.image.load("Sprites/bullet.png")
    bulletPng = pygame.transform.scale(bulletPng, (playerSize * 7/17, playerSize * 7/17))
    bulletType = "Bullet"
    timeAlive = 1

    def __init__(self, x, y, player, vect, speed, *type): # When passed as -1, the vect instead becomes the player
        self.x = x
        self.y = y # Position assignment
        self.display = pygame.display.get_surface() # Display assignment
        self.speed = speed
        if vect == -1: # Check if want to target player
            vector = pygame.math.Vector2(player.x - self.x, player.y - self.y)
        else:
            vector = vect # Assigning custom vect
        self.unitVector = vector.normalize() # Normalise vector to be in standard magnitude
        if str(type) != "()":
            if type[0] == "yellow":
                self.bulletPng = pygame.image.load("Sprites/BulletYellow.png")
                self.bulletPng = pygame.transform.scale(self.bulletPng, (playerSize * 7/17, playerSize * 7/17))
    
    def update(self, ms):
        self.x += self.unitVector.x * self.speed * ms
        self.y += self.unitVector.y * self.speed * ms
        self.display.blit(self.bulletPng, (self.x, self.y))

class Spike():

    # Imports all the necessary images for the spike
    attackOutlineSprite = pygame.image.load("Sprites/WizardAttackOutline.png")
    attackOutlineSprite = pygame.transform.scale(attackOutlineSprite, (HEIGHT / 12, HEIGHT / 12))
    WizardAttackSprite = pygame.image.load("Sprites/WizardSpike.png")
    WizardAttackSprite = pygame.transform.scale(WizardAttackSprite, (HEIGHT / 12, HEIGHT / 12))
    bulletType = "Spike"

    def __init__(self, player): ## When passed as -1, the vect instead becomes the player
        self.x = random.randint(WIDTH / 8, WIDTH * 7/8)
        self.y = random.randint(HEIGHT / 8, HEIGHT * 7/8)
        self.display = pygame.display.get_surface() # Display assignment
        self.timeAlive = 1500
        self.state = "Warning"
    
    def update(self, ms):
        self.timeAlive -= ms
        if self.timeAlive > 800: # First 700 ms
            self.display.blit(self.attackOutlineSprite, (self.x, self.y))
        elif self.timeAlive > 0: # Last 800 ms
            self.display.blit(self.WizardAttackSprite, (self.x, self.y))
            self.state = "Active" # Enables hitbox
        else:
            self.state = "Dead" # Disables projectile

    