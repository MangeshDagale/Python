def checkDivision(No1):
    if No1%3==0 and No1%5==0:
        return True
    else:
        return False

def main():
    a=int(input("Enter the number: "))
    ans=checkDivision(a)

    if ans==True:
        print(a,": Divisible by 3 and 5")
    else:
        print(a,": Not Divisible by 3 and 5")

if __name__=="__main__":
    main() 