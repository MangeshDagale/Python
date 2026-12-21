from sys import getsizeof 

def main():
    Ans=int(input("Enter the Number :"))
    print("Data type is: ",type(Ans))
    print("Memory Address is : ",id(Ans))
    Size=getsizeof(Ans)
    print("Size in bytes: ",Size)

if __name__=="__main__":
 main()


 """
 o/p:

Enter the Number :246
Data type is:  <class 'int'>
Memory Address is :  140731555234736
Size in bytes:  28
 """