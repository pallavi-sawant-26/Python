# write a program whch accepts one number and prints all odd numbers till that number

def OddNum(n):
   for i in range(1, n+1):
        if(i % 2 != 0):
            print(i)

def main():
    Num = int(input("Enter a number: "))  
    OddNum(Num)

if __name__=="__main__":
    main()