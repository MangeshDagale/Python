LargestX =lambda no1,no2,no3:no1 if no1>no2 and no1>no3 else no2 if no2>no3 else no3

def main():
    no1=int(input("Enter the Number: "))
    no2=int(input("Enter the Number: "))
    no3=int(input("Enter the Number: "))
    print("Largest of Number is : ",LargestX(no1,no2,no3))

if __name__=="__main__":
    main() 

