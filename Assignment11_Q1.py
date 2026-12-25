def CheckPrime(No):
    if No <= 1:
        return False

    for i in range(2, No):
        if No % i == 0:
            return False

    return True

def main():
    a=int(input("Enter number to check : "))
    ans=CheckPrime(a)

    if ans== True:
        print("Number is Prime")
    else:   
        print("Number is not Prime")

if __name__ =="__main__":
    main()  