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
    numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight = e.calculateBlockQuantity(WIDTH,HEIGHT, SIZEOFBLOCK)
    nextStep = 0
    grid = np.zeros((numOfBlocksHorizontal, numOfBlocksVertical))
    middle = e.findMiddle(numOfBlocksHorizontal)
    grid[0][middle] = s.SAND

    while running:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        if keys[pygame.K_ESCAPE]:
            running = False
        
        
        screen.fill(s.BLACK)

        d.drawGrid(screen, numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight, SIZEOFBLOCK)

        if nextStep != 0:
            nextStep -= 1
        else:
            
            nextStep = 30

        d.drawSand()


        pygame.display.flip()
        clock.tick(60)
    pygame.quit()   


if __name__ == '__main__':
    main()