def Multi(No1,No2):
    Result = 0 #data type integer as = 0
    Result = No1 * No2
    return Result

def main():
    Value1 = int(input("Enter first Number : "))
    Value2 = int(input("Enter second Number : "))

    Ans = Multi(Value1,Value2) #business logic

    print("Multiplication is :", Ans)

if __name__ == "__main__" : #execution start here
    main()