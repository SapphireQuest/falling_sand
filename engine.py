import numpy as np
import copy
import random
import settings as s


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
    for row in range(rows-1, -1, -1):
        for col in range(columns-1, -1 ,-1):
            if newGrid[row,col] == s.SAND and row != rows-1:
                rowDirection = row+1
                colDirection = col
                if newGrid[row+1, col] != 0:
                    rowDirection, colDirection = checkDiagonals(newGrid, row, col, columns) 

                if rowDirection != row:
                    newGrid[rowDirection, colDirection] = s.SAND
                    newGrid[row, col] = 0
                
    return newGrid


def checkDiagonals(grid, row, col, columns):
    if col == 0 and grid[row+1, col+1] == 0:
        return row+1, col+1

    elif col == 0 and grid[row+1, col+1] != 0:
        return row, col

    elif col == columns-1 and grid[row+1, col-1] == 0:
        return row+1, col-1

    elif col == columns-1 and grid[row+1, col-1] != 0:
        return row, col
    
    elif grid[row+1, col-1] != 0 and grid[row+1, col+1] != 0:
        return row, col
    
    elif grid[row+1, col-1] != 0 and grid[row+1, col+1] == 0:
        return row+1, col+1
    
    elif grid[row+1, col-1] == 0 and grid[row+1, col+1] != 0:
        return row+1, col-1
    
    else:
        options = [-1,1]
        return row+1, col+random.choice(options)



def drawBlock(mousePos, sizeOfBlock, grid, typeOfBlock):
    mouseY, mouseX = mousePos
    blockX = mouseX // sizeOfBlock
    blockY = mouseY // sizeOfBlock
    if grid[blockX, blockY] != typeOfBlock:
        grid[blockX, blockY] = typeOfBlock    

def resetGrid(grid, rows, columns):
    for row in range(rows):
        for col in range(columns):
            grid[row, col] = 0

def checkIfPossiblePlacement(mousePos, sizeOfBlock, grid, columns):
    mouseY, _ = mousePos
    blockY = mouseY // sizeOfBlock
    okay = True
    if blockY == columns:
        okay = False
    if np.count_nonzero(grid == 3) > 2:
        okay = False
    return okay

def handlePlacers(grid, rows, columns):
    for row in range(rows):
        for col in range(columns):
            if grid[row, col] == s.PLACER and grid[row+1, col] == 0:
                grid[row+1, col] = s.SAND