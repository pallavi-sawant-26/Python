# Write a program which accptes one number and prints sum of first N natural numbers
# Input: 5
# Output: 15

def Sum(n):
    Total = 0
    for i in range(1, n + 1):
        Total += i
    print("Sum: ", Total)

def main():
    Num = int(input("Enter a number: "))  
    Sum(Num)

if __name__=="__main__":
    main()