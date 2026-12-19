from lecture_4 import square
import sys

def main():
    test()
 
def test():
    try:
        assert square(2) == 4
        assert square(3) == 9
    except AssertionError:
        print("Unsuccesful! ")
    else:
        print("Succesful! ")
    
if __name__ == "__main__":
    main()