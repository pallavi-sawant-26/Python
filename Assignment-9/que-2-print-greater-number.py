# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number
# Input: 10, 20
# Output: 20 is greater

def ChkGreater(No1,No2):
    if(No1 > No2):
        print(No1, "is greater")
    else:
        print(No2,"is greater")

def main():
    firstNumber = int(input("Enter first number"))  
    secondNumber = int(input("Enter second number"))
    ChkGreater(firstNumber,secondNumber)

if __name__=="__main__":
    main()