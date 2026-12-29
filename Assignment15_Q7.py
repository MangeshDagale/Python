StrLen = lambda a:len(a)>5


def main():
  Data=["Doom","Spiderman","Ironman","thor","Hulk"]
  print("Input Data: ",Data)

  FData=list(filter(StrLen,Data))
  print("Strings with length greater than 5:",FData)

 
if __name__=="__main__":
  main()