from functools import reduce


MultiplicationX  = lambda a,b:a*b


def main():
  Data=[20,45,18,75,95,93,10]
  print("Input Data: ",Data)
  RData=reduce(MultiplicationX,Data)
  print("Multiplication of list:",RData)

 
if __name__=="__main__":
  main()