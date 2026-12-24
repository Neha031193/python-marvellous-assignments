def AddDigit(number):
    total = 0
    while number > 0:       #using while as dont know how many times to repeat
        digit = number % 10
        total = total + digit
        number = number // 10

    return total

def main():
    no = int(input("Enter No : "))
    result = AddDigit(no)
    print("sum of digit is : ", result)
   
if __name__ == "__main__" : #execution start here
    main()
