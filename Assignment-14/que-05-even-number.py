# Write a lambda function which accepts one number and returns True if number is even otherwise False.

checkEven = lambda n: n % 2 == 0

def main():
    num = int(input("Enter a number "))
    Result  = checkEven(num)
    print("Even number:", Result)

if __name__=="__main__":
    main()