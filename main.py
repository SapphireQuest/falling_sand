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
SIZEOFBLOCK = 40


def main():
    running = True
    paused = False
    numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight = e.calculateBlockQuantity(WIDTH,HEIGHT, SIZEOFBLOCK)
    nextStep = 0
    nextSand = s.NEXTSAND
    grid = np.zeros((numOfBlocksVertical, numOfBlocksHorizontal)) # first number of row, then number of column
    middle = e.findMiddle(numOfBlocksHorizontal)
    grid[0, middle] = s.SAND


    while running:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONUP:
                mousePos = pygame.mouse.get_pos()
                e.changeBlock(mousePos, SIZEOFBLOCK, grid) 
                
        if keys[pygame.K_ESCAPE]:
            running = False
        if keys[pygame.K_r]:
            e.resetGrid(grid, numOfBlocksVertical, numOfBlocksHorizontal)
        if keys[pygame.K_SPACE]:
            paused = not paused
             
        
        screen.fill(s.BLACK)

        d.drawSand(screen, numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight, SIZEOFBLOCK, grid)

        if not paused:
            if nextStep != 0:
                nextStep -= 1
            else:
                grid = e.moveSand(grid, numOfBlocksVertical, numOfBlocksHorizontal)
                if nextSand != 0:
                    nextSand -= 1
                else:
                    grid[0, middle] = s.SAND
                    nextSand = s.NEXTSAND
                nextStep = s.NEXTSTEP



        pygame.display.flip()
        clock.tick(60)
    pygame.quit()   


if __name__ == '__main__':
    main()