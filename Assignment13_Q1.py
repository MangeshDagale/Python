def AreaRectangle(l, w):
    return l * w

def main():
    l1=int(input("Enter the length :"))
    w1=int(input("Enter the width :"))
    ans=AreaRectangle(l1,w1)
    print("Area of rectangle is : ",ans)

if __name__=="__main__":
    main()