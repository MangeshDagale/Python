def Fact(No):
     fact=1
     i=1
     while i <= No:
        fact=fact*i
        i=i+1
     return fact 


def main():
      a=int(input("Enter the Number: "))
      ans=Fact(a)
      print("Factorial is:",ans)
      return ans


if __name__=="__main__":
      main()    