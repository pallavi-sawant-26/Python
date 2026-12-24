# Write a program which accepts one number and prints factorial of that number
# Input: 5
# Output: 120

def Factorial(n):
    Fact = 1
    for i in range(1, n + 1):
        Fact = Fact*i
    print("Factorial is: ", Fact)

def main():
    Num = int(input("Enter a number: "))  
    Factorial(Num)

if __name__=="__main__":
    main()