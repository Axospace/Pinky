import pygame, random

import Enemy
import Room
import Player
import KeyPuzzle
import LightPuzzle

roomList = []
linksH = []
linksV = []
roomList = []

WIDTH = pygame.display.Info().current_w; HEIGHT = pygame.display.Info().current_h

def generateRooms(roomsToGenerate, player):
    baseCoordinates = (0, 0) # Sets startpoint to origin
    makeBaseRoom() # Creates base room
    for n in range(1, roomsToGenerate): # iterates through amount of rooms
        coord = getCoordForBranch(baseCoordinates) # Gets coord to append room to
        if coord == None or coord == []: # If branch is impossible 
            while coord == None or coord == []:
                baseCoordinates = reselectBaseCoordinates() # reselect room
                coord = getCoordForBranch(baseCoordinates) # get possible coord and retry
        room = Room.roomDataContainer(n, makeObjectList(player), coord) # Creates a base room with ID of n
        roomIDtoBranchFrom = getRoomID(baseCoordinates)
        amendLinkLists(baseCoordinates, coord, roomIDtoBranchFrom, n)
        roomList.append(room) # Adds the room to the room list
        baseCoordinates = coord # resets base coordinates to be of the current
        if random.randint(1, 4) == 1:
            baseCoordinates = reselectBaseCoordinates()
    return roomList, linksH, linksV # At the end returns all the data lists

def makeBaseRoom(): # The first room the player starts in
    baseRoom = Room.roomDataContainer(0, [], (0, 0))
    roomList.append(baseRoom) # Appends to main list

def makeObjectList(player): # Creates a list with a random arrangement of enemies
    list = [] # Instantiates empty list

    arrangement = random.randint(1, 7) # Different room layouts

    if arrangement == 1:
        bloopCount = random.randint(0, 2)
        wizardCount = random.randint(0, 2)
        triangleGuy = random.randint(0, 2) 
        keyPuzzle = 0
        lightPuzzle = 0

    elif arrangement == 2:
        bloopCount = random.randint(3, 5)
        wizardCount = 0
        triangleGuy = 0
        keyPuzzle = 0
        lightPuzzle = 0
    
    elif arrangement == 3:
        bloopCount = 0
        wizardCount = random.randint(2, 4)
        triangleGuy = 0
        keyPuzzle = 0
        lightPuzzle = 0
    
    elif arrangement == 4:
        bloopCount = 0
        wizardCount = 0
        triangleGuy = random.randint(2, 3)
        keyPuzzle = 0
        lightPuzzle = 0
    
    elif arrangement == 5:
        bloopCount = 0
        wizardCount = 0
        triangleGuy = 0
        keyPuzzle = 1
        lightPuzzle = 0
    
    elif arrangement == 6:
        bloopCount = random.randint(0, 1)
        wizardCount = random.randint(0, 1)
        triangleGuy = 0
        keyPuzzle = 1
        lightPuzzle = 0
    
    elif arrangement == 7:
        bloopCount = random.randint(0, 1)
        wizardCount = random.randint(0, 1)
        triangleGuy = 0
        keyPuzzle = 0
        lightPuzzle = 1

    for n in range(0, bloopCount): # Loops through that amount of times
        x = random.randint(WIDTH / 8, WIDTH * 7/8) # Assigns x position
        y = random.randint(HEIGHT / 8, HEIGHT * 7/8) # Assigns y position
        list.append(Enemy.Bloop(x, y, 1000, 3000, player)) # Appends object to list

    for n in range(0, wizardCount): # Loops through that amount of times
        x = random.randint(WIDTH / 8, WIDTH * 7/8) # Assigns x position
        y = random.randint(HEIGHT / 8, HEIGHT * 7/8) # Assigns y position
        list.append(Enemy.SpikeWizard(x, y, 1000, 3000, player)) # Appends object to list
    
    for n in range(0, triangleGuy): # Loops through that amount of times
        x = random.randint(WIDTH / 8, WIDTH * 7/8) # Assigns x position
        y = random.randint(HEIGHT / 8, HEIGHT * 7/8) # Assigns y position
        list.append(Enemy.TriangleGuy(x, y, 1000, 3000, player)) # Appends object to list
    
    for n in range(0, keyPuzzle):
        keys = random.randint(3, 7)
        list.append(KeyPuzzle.KeyPuzzle(keys, player))
    
    for n in range(0, lightPuzzle):
        mirrors = random.randint(3, 8)
        list.append(LightPuzzle.LightPuzzle(player, mirrors))

    return list

def reselectBaseCoordinates():
    roomToBranchFrom = random.choice(roomList)
    return roomToBranchFrom.coords

def amendLinkLists(coord, coord2, coordRoomID, coord2RoomID):
    if coord[0] == coord2[0]: # Direction is vertical
        if coord[1] < coord2[1]: # If coord is to the right of coord2
            linksV.append((coordRoomID, coord2RoomID)) # appends change to v links
        elif coord[1] > coord2[1]: # If coord is to the left of coord2
            linksV.append((coord2RoomID, coordRoomID)) # appends change to v links
    elif coord[1] == coord2[1]: # Direction is horizomntal
        if coord[0] < coord2[0]: # If coord is below coord2
            linksH.append((coordRoomID, coord2RoomID)) # appends change to h links
        elif coord[0] > coord2[0]: # If coord is above coord2
            linksH.append((coord2RoomID, coordRoomID)) # appends change to h links

def checkForBranchDirection(coord1, coord2):
    if coord1[0] == coord2[0]: # If the vertical components are equal
        return "Vertical"
    elif coord1[1] == coord2[1]: # If the horizontal components are equal
        return "Horizontal"

def getCoordForBranch(originalCoord): # Takes in current rooms coordinates
    branchableDirections = returnBranchables(originalCoord) # Possible branches that dont cause collisions
    if branchableDirections == []: # If list is empty
        return None # No directions are available; call branch from another room
    else:
        return random.choice(branchableDirections) # Random entry from list

def getRoomID(coords):
    for room in roomList: # Iterates through roomList
        if room.coords == coords: # When it finds a match
            return room.currentID

def checkForRoomAtCoord(coord):
    for room in roomList: # Iterates through roomList
        if room.coords == coord:
            return True # Room is present
        return False # No room found

def returnBranchables(originalCoord): # Checks if there is a space available for the room to branch off of.
    dirs = []
    if not checkForRoomAtCoord((originalCoord[0] + 1, originalCoord[1])): # Checks for rooms right
        dirs.append((originalCoord[0] + 1, originalCoord[1])) # Appends located coordinate
    if not checkForRoomAtCoord((originalCoord[0] - 1, originalCoord[1])): # Checks for rooms left
        dirs.append((originalCoord[0] - 1, originalCoord[1])) # Appends located coordinate
    if not checkForRoomAtCoord((originalCoord[0], originalCoord[1] + 1)): # Checks for rooms down
        dirs.append((originalCoord[0], originalCoord[1] + 1)) # Appends located coordinate
    if not checkForRoomAtCoord((originalCoord[0], originalCoord[1] - 1)): # Checks for rooms up
        dirs.append((originalCoord[0], originalCoord[1] - 1)) # Appends located coordinate
    return dirs # Returns a list of branchable directions