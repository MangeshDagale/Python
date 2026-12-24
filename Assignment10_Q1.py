def tableOfNum(No1):
    for i in range(1,11):
       print(i*No1)

def main():
    a=int(input("Enter the number: "))
    ans=tableOfNum(a)
    return ans
if __name__=="__main__":
   main()