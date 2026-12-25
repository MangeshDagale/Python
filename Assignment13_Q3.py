def CheckPerfect(No):
    if No <= 0:
        return False
    dsum = sum(i for i in range(1, No) if No % i == 0)
    return dsum == No


def main():
    num = int(input("Enter a number: "))
    ans = CheckPerfect(num)
    if ans == True:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

if __name__ == "__main__":
    main()