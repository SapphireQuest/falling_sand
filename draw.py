import pygame
import settings as s

def drawGrid(screen, numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight, sizeOfBlock):
    for blockH in range(numOfBlocksHorizontal):
        for blockV in range(numOfBlocksVertical):
            x = blockH*sizeOfBlock
            y = blockV*sizeOfBlock
            rect = (x + offsetWidth, y + offsetHeight, sizeOfBlock, sizeOfBlock)
            pygame.draw.rect(screen, s.WHITE, rect, 1)


def drawSand():
    