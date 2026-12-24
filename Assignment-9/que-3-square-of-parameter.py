# Write a program which accptes one number and prints square of that number
# Input: 5
# Output: 25

def Square(X):
    return X * X
   

def main():
    num = int(input("Enter a number:"))
    Result = Square(num)
    print("Square of", num, "is", Result)

if __name__=="__main__":
    main()