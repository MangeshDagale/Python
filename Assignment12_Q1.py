def CheckVowel(a):
    a=a.lower()
    if len(a)==1 and  a.isalpha():
        if a in ('aeiou'):
            return True
        else:
            return False
   

def main():
    ch = input("Enter a character: ")
    ans = CheckVowel(ch)
    if ans == True:
        print("Character is a vowel")
    elif ans == False:
        print("Character is not a vowel")   

    else:
        print("Invalid input.")

if __name__ == "__main__":
    main()