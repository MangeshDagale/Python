MinN =lambda no1,no2: no1 if no1<no2 else no2

def main():
    no1=int(input("Enter the Number: "))
    no2=int(input("Enter the Number: "))
    print("minimum Number is : ",MinN(no1,no2))

if __name__=="__main__":
    main() 

