CheckEvn  = lambda a:a%2==0


def main():
  Data=[20,45,18,75,95,93,10]
  print("Input Data: ",Data)
  FData=list(filter(CheckEvn,Data))
  print("Even numbers in the list:",FData)

 
if __name__=="__main__":
  main()