# Write a program which accepts one number and checks whether its divisible by 3 and 5
# Input : 15
# Output: Divisible by 3 and 5

def Divisible(X):
    if(X % 3 == 0 and X % 5 == 0):
        print("Divisible by 3 and 5")

    elif(X % 3 == 0):
        print("Divisible by 3")

    elif(X % 5 == 0):
        print("Divisible by 5")

    else:
        print("Not divisible by 3 and 5")

def main():
    num = int(input("Enter a number:"))
    Divisible(num)

if __name__=="__main__":
    main()