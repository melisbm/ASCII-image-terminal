import cv2 as cv
from termcolor import colored

def printAscii(imageFile: str, size: int = 1, symbol: str = '@'):
    
    img = cv.imread(imageFile)
    
    if img is None:
        raise ValueError(f"unable to load image '{imageFile}'")

    asciiImage = ""

    for i in range(0, len(img), size):
        for j in range(0, len(img[i]), size):
            y = img[i][j]
            asciiImage += colored(symbol * 2, (y[2], y[1], y[0]))
        asciiImage += "\n"

    print(asciiImage)

