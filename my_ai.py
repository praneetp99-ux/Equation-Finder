wc= [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],

    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9],

    [1, 5, 9],
    [3, 5, 7]
]
b = []
c = 0

def main(c):
    if c is True:
        while True:

            print("You: ")
            print("""
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
            """)
            a = int(input("What's your move: "))
            b.append(a)

            for i in wc:
                an = all(n in b for n in i)

                if an == True:
                    print("You Win! ")
                    break
                else:
                    c += 1
                    continue

            return c

def chooser(c):
    if c <= 9:
        if c % 2 == 0:
            return True
        else:
            return False
    else:
        print("Draw")

if __name__ == "__main__":
    main(c)
