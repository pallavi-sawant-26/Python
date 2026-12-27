# Write a program which accepts one number and prints count of digits in that number.
# Input: 7521
# Output: 4

def main():
    num = input("Enter a number:")
    length = len(num)
    print(num,"has", length, "digits")

if __name__=="__main__":
    main()