def Even(No):
    i=1
    while i<=No:
        if i%2==0:
           print(i)
        i=i+1
    
def main():
    a=int(input("Enter the number: "))
    ans=Even(a)
    print(ans)

if __name__=="__main__":
    main()