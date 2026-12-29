from functools  import reduce
MinN = lambda a,b:a if a<b else b

def main():
  Data=[1,2,3,4,5,6]
  print("Input Data: ",Data)

  RData=reduce(MinN,Data)
  print("Minimum  element in list is:",RData)

 
if __name__=="__main__":
  main()