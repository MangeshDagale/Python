def ConvertToBinary(No):
    if No == 0:
        return "0"

    binary = ""
    n = abs(No)
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    if No < 0:
        binary = "-" + binary

    return binary


def main():
    num = int(input("Enter a number: "))
    ans = ConvertToBinary(num)
    print("Binary equivalent:", ans)


if __name__ == "__main__":
    main()