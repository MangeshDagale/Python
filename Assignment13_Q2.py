def AreaCircle(r,pi=3.14):
    return pi*r*r


def main():
    num=int(input("Enter radius: "))
    ans=AreaCircle(num)
    print("Area of circle is : ",ans)

if __name__=="__main__":    
    main()