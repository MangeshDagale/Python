def ChkGreater(No1,No2):
    
    if No1>No2:
        print(No1,"is greater")
    else:
        print(No2,"is greater")

def main(): 
    a=int(input("Enter the No1: "))
    b=int(input("Enter the No2: "))
    ans=ChkGreater(a,b)
    return ans

if __name__=="__main__":
    main()