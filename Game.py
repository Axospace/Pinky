import sys

import pygame
from pygame.locals import QUIT

pygame.init()
WIDTH = 1920; HEIGHT = 1080
DISPLAYSURF = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption('Thing')
ms = 0

import Player
import Room
import RoomMaker

enemies = []
player = Player.Player(WIDTH / 2, HEIGHT * 2/3, enemies)
clock = pygame.time.Clock()
updateList = [player]

roomList, hLinks, vLinks = RoomMaker.generateRooms(50, player)
room = Room.BaseRoom(roomList, player, updateList, hLinks, vLinks)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    room.update(ms)
    pygame.display.update()
    ms = clock.tick() 