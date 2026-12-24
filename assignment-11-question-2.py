def CountDigit(number):
    count = 0
    while number > 0:  #using while as dont know how many times to repeat
        count = count + 1
        number = number // 10

    return count

def main():
    no = int(input("Enter No : "))
    result = CountDigit(no)
    print("count is : ", result)
   
if __name__ == "__main__" : #execution start here
    main()
