from pyfiglet import Figlet
import sys
import random

def main():
    figlet = Figlet()

    a = figlet.getFonts()

    if len(sys.argv)  == 3 and sys.argv[1] in ["-f", "--fonts"]:
        f = sys.argv[2]

        if f not in a:
            sys.exit("Invalid usage")

    elif len(sys.argv)  == 1:
        f = random.choice(a)

    else:
        sys.exit("Invalid usage")

    figlet.setFont(font=f)

    s = input("Input: ")

    print(figlet.renderText(s))

if __name__ == "__main__":
    main()
