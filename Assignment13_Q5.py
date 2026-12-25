def CheckGrade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"


def main():
    marks = float(input("Enter marks: "))
    ans = CheckGrade(marks)
    print("Grade:", ans)


if __name__ == "__main__":
    main()