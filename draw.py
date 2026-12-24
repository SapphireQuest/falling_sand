import pygame
import settings as s


def drawSand(screen, numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight, sizeOfBlock, grid):
    for blockH in range(numOfBlocksHorizontal):
        for blockV in range(numOfBlocksVertical):
            
            if grid[blockV, blockH] == s.SAND:
               color = s.YELLOW
               border = 0
            elif grid[blockV, blockH] == s.FULLBLOCK:
                color = s.RED
                border = 0
            elif grid[blockV, blockH] == s.PLACER:
                color = s.GREEN
                border = 0
            else:
                continue
                # color = s.WHITE
                # border = 1

            x = blockH*sizeOfBlock
            y = blockV*sizeOfBlock
            rect = (x + offsetWidth, y + offsetHeight, sizeOfBlock, sizeOfBlock)
            pygame.draw.rect(screen, color, rect, border)


def drawInstructions(screen, myfont):
    texts = [
        "SAND = 1",
        "SOLID BLOCK = 2",
        "ERASE = 3",
        "PAUSE = P",
        "RESET = R",
        "PLACER = LMB"
    ]
    for i in range(len(texts)):
        label = myfont.render(texts[i], 1, (255,255,255))
        screen.blit(label, (10, i*15))

def drawPause(screen, myfont, width):
    label = myfont.render("PAUSED", 1, (255,255,255))
    screen.blit(label, (width - 100, 25))


def drawMode(screen, myfont, width, message):
    label = myfont.render(message, 1, (255,255,255))
    screen.blit(label, (width - 100, 10))
