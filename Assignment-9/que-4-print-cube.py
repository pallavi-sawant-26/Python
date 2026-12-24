# Write a program which accepts one number and prints cube of that number

def Cube(X):
    return X ** 3
   

def main():
    num = int(input("Enter a number:"))
    Result = Cube(num)
    print("Cube of", num, "is", Result)

if __name__=="__main__":
    main()