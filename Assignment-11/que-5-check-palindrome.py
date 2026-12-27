# Write a program which accepts one number and checks whether it is palindrome or not.
# Input: 121
# Output: Palindrome


def ReverseNum(n):
    Reverse=""
    for i in str(n):
        Reverse=i+Reverse
    return Reverse
    
def IsPalindrome(n):
    if(str(n)==ReverseNum(n)):
        return True
    else:
         return False  

def main():
    num=int(input("Enter a number:"))
    if IsPalindrome(num):
        print(num, "is a Palindrome")
    else:
        print(num, "is not a Palindrome")


if __name__=="__main__":
    main()