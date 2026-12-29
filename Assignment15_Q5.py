from functools  import reduce
MaxN = lambda a,b:a if a>b else b

def main():
  Data=[1,2,3,4,5,6]
  print("Input Data: ",Data)

  RData=reduce(MaxN,Data)
  print("Maximum element in list is:",RData)

 
if __name__=="__main__":
  main()