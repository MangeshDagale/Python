from functools  import reduce
AdditionOfEle = lambda a,b:a+b 

def main():
  Data=[1,2,3,4,5,6]
  print("Input Data: ",Data)

  RData=reduce(AdditionOfEle,Data)
  print("Sum of elements is:",RData)

 
if __name__=="__main__":
  main()