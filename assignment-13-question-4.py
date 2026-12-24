def binary(number):
    binary = ""
    if number == 0:
        binary = "0"
    while number > 0: 
        binary = str(number % 2) + binary
        number = number // 2
    print("binary :", binary )

def main():
    no = int(input("Enter No : "))
    binary(no)
   
if __name__ == "__main__" : #execution start here
    main()
