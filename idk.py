import inflect
p = inflect.engine()

def main():
    c = []
    try:
        while True:
            a = input("Name: ")
            c.append(a)
            
    except EOFError:
        c = p.join(c)

        print("")
        print("Adieu, adieu, to ", end="")

        print(c)
if __name__ == "__main__":
    main()
