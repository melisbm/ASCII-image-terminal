import cv2 as cv
from termcolor import colored
import sys

imageFile = sys.argv[1]
size = int(1 / float(sys.argv[2]))
symbol = sys.argv[3]

img = cv.imread(imageFile)

for i in range(0, len(img), size):
    for j in range(0, len(img[i]), size):
        y = img[i][j]
        print(colored(symbol * 2, (y[2], y[1], y[0])), end="")
    print() 