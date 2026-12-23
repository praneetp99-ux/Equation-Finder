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
y = [1, 2, 3, 4, 5, 6, 7, 8, 9]
con = "Oh No"

def main(con):
    for l in y:
        x = l%2

        if x != 0 and con == "Oh No":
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
                        con = "Oh"
                        break
                    else:
                        continue

        con = "Oh"
        return con

if __name__ == "__main__":
    main(con)