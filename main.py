import pygame
import numpy as np
import engine as e
import draw as d 
import settings as s


pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
WIDTH = screen.get_width()
HEIGHT = screen.get_height()
SIZEOFBLOCK = s.SIZEOFBLOCK
myfont = pygame.font.SysFont("monospace", 15)



def main():
    running = True
    paused = False
    sandMode = False
    solidBlockMode = False
    eraseMode = False
    numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight = e.calculateBlockQuantity(WIDTH,HEIGHT, SIZEOFBLOCK)
    nextStep = 0
    nextSand = s.NEXTSAND
    grid = np.zeros((numOfBlocksVertical, numOfBlocksHorizontal)) # first number of row, then number of column
    middle = e.findMiddle(numOfBlocksHorizontal)
    grid[0, middle] = s.SAND
    message = ""


    while running:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONUP:
                mousePos = pygame.mouse.get_pos()

                placementOkay = e.checkIfPossiblePlacement(mousePos, SIZEOFBLOCK, grid, numOfBlocksHorizontal)
                if placementOkay:
                    e.drawBlock(mousePos, SIZEOFBLOCK, grid, s.PLACER)


       
        if keys[pygame.K_ESCAPE]:
            running = False
        if keys[pygame.K_r]:
            e.resetGrid(grid, numOfBlocksVertical, numOfBlocksHorizontal)
        if keys[pygame.K_p]:
            paused = not paused
        if keys[pygame.K_1]:
            if not eraseMode and not solidBlockMode:
                sandMode = not sandMode
                if sandMode:
                    message = "SAND MODE"
                else:
                    message =""
        if keys[pygame.K_2]:
            if not eraseMode and not sandMode:
                solidBlockMode = not solidBlockMode
                if solidBlockMode:
                    message = "SOLID BLOCK MODE"
                else:
                    message = ""
        if keys[pygame.K_3]:
            if not sandMode and not solidBlockMode:
                eraseMode = not eraseMode
                if eraseMode:
                    message = "ERASE MODE"
                else: 
                    message = ""
             
        
        mousePos = pygame.mouse.get_pos()
        if solidBlockMode:
            e.drawBlock(mousePos, SIZEOFBLOCK, grid, s.FULLBLOCK)

        if eraseMode:
            e.drawBlock(mousePos, SIZEOFBLOCK, grid, 0)

        if sandMode:
            e.drawBlock(mousePos, SIZEOFBLOCK, grid, s.SAND)

        
        
        screen.fill(s.BLACK)
        d.drawInstructions(screen, myfont)
        if paused:
            d.drawPause(screen, myfont, WIDTH)
        d.drawMode(screen, myfont, WIDTH, message)

        d.drawSand(screen, numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight, SIZEOFBLOCK, grid)

        if not paused:
            if nextStep != 0:
                nextStep -= 1
            else:
                grid = e.moveSand(grid, numOfBlocksVertical, numOfBlocksHorizontal)
                if nextSand != 0:
                    nextSand -= 1
                else:
                    e.handlePlacers(grid, numOfBlocksVertical, numOfBlocksHorizontal)
                    nextSand = s.NEXTSAND
                nextStep = s.NEXTSTEP



        pygame.display.flip()
        clock.tick(60)
    pygame.quit()   


if __name__ == '__main__':
    main()