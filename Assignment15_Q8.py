DivNum   = lambda a:a%3==0 and a%5==0


def main():
  Data=[20,45,18,75,95,93,10]
  print("Input Data: ",Data)

  FData=list(filter(DivNum,Data))
  print("Numbers divisible by 3 and 5:",FData)

 
if __name__=="__main__":
  main()