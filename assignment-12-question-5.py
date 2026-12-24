def reverse(number):
    while number > 0:
        print(number, end=" ") #end = " " pint number 
        number = number - 1
    print() # removing % at end

def main():
    no = int(input("Enter No : "))
    reverse(no)
   
if __name__ == "__main__" : #execution start here
    main()
