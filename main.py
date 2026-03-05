import sys
import asciiTools

def main():

    image_path = sys.argv[1]

    if(len(sys.argv) > 2):

        global size
        size = float(sys.argv[2])

    if(len(sys.argv) > 3):

        global symbol
        symbol = sys.argv[3]


    print(asciiTools.build_ascii(image_path, size, symbol))

if __name__ == "__main__":
    main()