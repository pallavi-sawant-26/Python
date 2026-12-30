# Write a lambda function which accepts one number and returns square of that number.

displaySquare = lambda n: n * n

def main():
    num=int(input("Enter a number:"))
    Result= displaySquare(num)

    print("Square of", num, "is", Result)

if __name__=="__main__":
    main()