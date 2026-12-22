def calculateBlockQuantity(width, height, sizeOfBlock):
    offsetWidth = (width % sizeOfBlock) // 2
    offsetHeight = (height % sizeOfBlock) // 2
    numOfBlocksHorizontal = width // sizeOfBlock
    numOfBlocksVertical = height // sizeOfBlock
    return numOfBlocksHorizontal, numOfBlocksVertical, offsetWidth, offsetHeight
    
def findMiddle(numOfBlocksHorizontal):
    return (numOfBlocksHorizontal-1)//2
