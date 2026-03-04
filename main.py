import sys
import asciiTools

def main():
    imageFile = sys.argv[1]
    size = 1
    symbol = '@'
    if(len(sys.argv) > 2):
        size = int(1 / float(sys.argv[2]))
    if(len(sys.argv) > 3):
        symbol = sys.argv[3]

    asciiTools.printAscii(imageFile, size, symbol)

if __name__ == "__main__":
    main()