# Write a program which accepts one number and prints that many numbers starting from 1.
# Input: 5
# Output: 1 2 3 4 5

def printNum(n):
    ans=""
        
    for i in range(1, n+1):
        ans = ans + " " + str(i)
    return ans

def main():
    num=int(input("Enter a number : "))
    Result = printNum(num)
    print(Result)

if __name__ == "__main__":
    main()    