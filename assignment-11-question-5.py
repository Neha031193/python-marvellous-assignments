def palindrome(number):
    rev = 0
    while number > 0:       #using while as dont know how many times to repeat
        digit = number % 10
        rev = rev * 10 + digit
        number = number // 10

    return rev

def main():
    no = int(input("Enter No : "))
    result = palindrome(no)
  
    if(result == no):
        print("Palindrome")
    else :
        print("Not Palindrome") 
   
if __name__ == "__main__" : #execution start here
    main()