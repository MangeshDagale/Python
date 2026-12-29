CheckOdd = lambda No:No%2!=0


def main():
  Data=[1,2,3,4,5,6]
  print("Input Data: ",Data)

  FData=list(filter(CheckOdd,Data))
  print("Odd numbers are:",FData)

 
if __name__=="__main__":
  main()