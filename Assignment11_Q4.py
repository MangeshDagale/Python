def PrintReverse(No):
    count=0
    digit=0
    sum=0
    
    
    while No!=0:
        digit=No%10
        print(digit)
        count=count+1
        No=No//10
    

def  main():
    a=int(input("Enter number to check : "))
    ans=PrintReverse(a) 
    print("Sum of digits in the number :",ans)

if __name__ =="__main__":
    main() 