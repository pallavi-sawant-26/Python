# Write a lambda function which accepts two numbers and returns maximum number.
maxNumber = lambda n1, n2: n1 if n1 > n2 else n2

def main():
    num1 = int(input("Enter first number"))
    num2 = int(input("Enter second number"))
    Result  = maxNumber(num1, num2)
    print("maximum number is", Result)

if __name__=="__main__":
    main()