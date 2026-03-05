import cv2 as cv
from termcolor import colored

def build_ascii(image_path: str, size: int = 1, symbol: str = '@'):
    
    img = cv.imread(image_path)
    
    if img is None:
        raise ValueError(f"unable to load image '{image_path}'")
    
    if size > 1 or size < 0:
        raise ValueError(f"size must be between 0 and 1: {size}")
    
    divider = int(1 / size)

    ascii_image = ""

    for row in range(0, len(img), divider):

        for col in range(0, len(img[row]), divider):

            pixel = img[row][col]
            ascii_image += colored(symbol * 2, (pixel[2], pixel[1], pixel[0]))

        ascii_image += "\n"

    return ascii_image