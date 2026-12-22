import numpy as np
import settings as s
import copy
def calculateBlockQuantity(width, height, sizeOfBlock):
    offsetWidth = (width % sizeOfBlock) // 2
    offsetHeight = (height % sizeOfBlock) // 2
    numOfBlocksHorizontal = width // sizeOfBlock
    numOfBlocksVertical = height // sizeOfBlock
    return numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight
    
def findMiddle(numOfBlocksHorizontal):
    return (numOfBlocksHorizontal-1)//2


def moveSand(grid, rows, columns):
    newGrid = copy.deepcopy(grid)
    for row in range(rows):
        for col in range(columns):
            if grid[row,col] == s.SAND and row != rows-1:
                newGrid[row+1, col] = s.SAND
                newGrid[row, col] = 0
    return newGrid
                