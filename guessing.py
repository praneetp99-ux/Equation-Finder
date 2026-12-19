import random

def main():
    while True:
        a = input("Level: ")

        try:
            int(a)
        except ValueError:
            continue
        else:
            pass

        if int(a) < 0:
            continue
        
        else:
            break

    b = random.randint(1, int(a))

    while True:
        answer = input("Guess: ")

        try:
            d = int(answer) + 2
        except TypeError:
            continue
        else:
            pass

        if int(answer) < 0:
            continue
        
        break

    while True:
        if int(answer) == b:
            print("Just right! ")
            break
        elif int(answer) > b:
            print("Too large! ")
        elif int(answer) < b:
            print("Too small!")

if __name__ == "__main__":
    main()