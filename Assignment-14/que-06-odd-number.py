# Write a lambda function which accepts one number and returns True if number is odd otherwise False.

checkOdd = lambda n: n % 2 != 0

def main():
    num = int(input("Enter a number "))
    Result  = checkOdd(num)
    print("Odd number:", Result)

if __name__=="__main__":
    main()