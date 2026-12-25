def CountNum(No):
    count=0
    digit=0
    
    while No!=0:
        digit=No%10
        count=count+1
        No=No//10
    return count

def  main():
    a=int(input("Enter number to check : "))
    ans=CountNum(a) 
    print("Count of numbers in the digit :",ans)

if __name__ =="__main__":
    main() 