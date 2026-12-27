# Write a program which accepts one character and checks whether it is vowel or consonant.
# Input: a
# Output: Vowel

def isVowel(c):
    Vowel=["a","e","i","o","u", "A","E","I","O","U"]
    for i in Vowel:
        if(c==i):
            return True



def main():
    Char=input("Please enter a character: ")
    if(len(Char) != 1):
        print("Enter only 1 Character")
        return
        
    
    Result = isVowel(Char)

    if(Result):
        print(Char, "is a Vowel")
    else:
        print(Char, "is a Consonant")

if __name__=="__main__":
    main()