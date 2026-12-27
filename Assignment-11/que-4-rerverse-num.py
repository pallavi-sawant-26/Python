# Write a program which accepts one number and prints reverse of that number.
# Input: 123
# Output: 321

def ReverseNum(n):
    Reverse=""
    for i in str(n):
        Reverse=i+Reverse
    return Reverse


def main():
    num=int(input("Enter a number:"))
    Result = ReverseNum(num)
    print("Reverse of", num, "is: ", Result)

if __name__=="__main__":
    main()