def FactN(num):
    for i in range(1, num + 1):
        if num % i == 0:
            print(i)
    print()

def main():
    number = int(input("Enter a number: "))
    ans = FactN(number)
    return ans

if __name__ == "__main__":
    main()