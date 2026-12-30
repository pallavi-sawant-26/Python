# Write a lambda function which accepts one number and returns cube of that number.

displayCube = lambda n: n ** 3

def main():
    num=int(input("Enter a number:"))
    Result= displayCube(num)

    print("Cube of", num, "is", Result)

if __name__=="__main__":
    main()