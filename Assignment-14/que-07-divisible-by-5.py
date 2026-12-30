# Write a lambda function which accepts one number and returns True if divisible by 5.

checkDivisible = lambda n: n % 5 == 0

def main():
    num = int(input("Enter a number "))
    Result  = checkDivisible(num)
    print(num, "divisible by 5:", Result)

if __name__=="__main__":
    main()