# Write a program which accepts one number and prints muliplication table of that number
# Input: 4
# Output: 4, 8, 12, 16, 20, 24, 28, 32, 36, 40

def MultiTable(n):
    for i in range(1, 11):
        print(n*i)
    

def main():
    Num = int(input("Enter a number: "))  
    MultiTable(Num)

if __name__=="__main__":
    main()