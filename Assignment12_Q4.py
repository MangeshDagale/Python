def SNumber(No):
    for i in range(1, No + 1):
        print(i)
    print()

def main():
    num = int(input("Enter a number: "))
    ans = SNumber(num)
    return ans

if __name__ == "__main__":
    main()