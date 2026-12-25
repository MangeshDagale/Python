Addition = lambda No1,No2:No1+No2
Subtraction = lambda No1,No2:No1-No2        
Multiplication = lambda No1,No2:No1*No2
Division = lambda No1,No2:No1/No2




def main():
    No1=int(input("Enter 1st Number :  "))
    No2=int(input("Enter 2nd Number :  "))

    print("Adddition of two numbers is : ",Addition(No1,No2))
    print("Subtraction of two numbers is : ",Subtraction(No1,No2))
    print("Multiplication of two numbers is : ",Multiplication(No1,No2))
    print("Division of two numbers is : ",Division(No1,No2))

if __name__ =="__main__":
    main()
        