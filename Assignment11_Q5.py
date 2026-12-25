def CheckPallindrome(No):
   temp=0
   rev=0
   temp=No

   while No>0:
       num=No%10
       rev=rev*10+num
       No=No//10
       
   return rev==temp    
    
def  main():
    a=int(input("Enter number to check : "))
    ans=CheckPallindrome(a) 
    if ans==True:
        print("Number is Pallindrome")
    else:           
        print("Number is not Pallindrome")


if __name__ =="__main__":
    main() 