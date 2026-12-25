def CountNum(No):
    count=0
    digit=0
    sum=0
    
    while No!=0:
        digit=No%10
        count=count+1
        sum=sum+digit
        No=No//10
    return sum

def  main():
    a=int(input("Enter number to check : "))
    ans=CountNum(a) 
    print("Sum of digits in the number :",ans)

if __name__ =="__main__":
    main() 