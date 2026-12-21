def Multiplication(No1, No2):
    return No1 * No2

def main():
    Input1 = int(input("Enter first number:"))
    Input2 = int(input("Enter second number: "))
                
    Ans = Multiplication(Input1, Input2)
    print(Input1, "multiply by", Input2, "=", Ans)

if __name__=="__main__":
    main()