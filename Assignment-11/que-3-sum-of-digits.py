# Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def SumDigit(n):
    Sum=0
    for i in n:
        Sum = Sum + int(i)
    return Sum


def main():
    num = input("Enter a number: ")
    Result = SumDigit(num)
    print("Sum of", num, "digit is", Result)

if __name__=="__main__":
    main()