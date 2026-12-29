SquareX = lambda No:No**2

def main():
  Data=[1,2,3,4,5,6]
  print("Input Data: ",Data)

  MData=list(map(SquareX,Data))
  print("square of numbers:",MData)

if __name__=="__main__":
  main()