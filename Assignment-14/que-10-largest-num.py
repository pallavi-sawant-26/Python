# Write a lambda function which accepts three numbers and returns largest number.

largestNumber = lambda n1, n2, n3: n1 if n1 > n2 and n1 > n3 else n2 if n2 > n3 and n2 > n3 else n3

def main():
    num1 = int(input("Enter first number "))
    num2 = int(input("Enter second number "))
    num3 = int(input("Enter third number "))
    Result = largestNumber(num1, num2, num3)
    print("Largest number is", Result)

if __name__=="__main__":
    main()