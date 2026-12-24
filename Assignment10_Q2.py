def Sum(No):
    i=0
    sum=0
    while(i<=No):
        sum=sum+i
        i=i+1
    return sum
def main():
    a=int(input("Enter the Number: "))
    ans=Sum(a)
    print("Sum is:",ans)
if __name__=="__main__":
    main()

