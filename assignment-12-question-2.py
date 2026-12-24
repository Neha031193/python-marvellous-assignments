def factors(number):
    for i in range(1, number + 1):
        if number % i == 0:
            print (i," ")

def main():
    no = int(input("Enter No : "))
    factors(no)
   
if __name__ == "__main__" : #execution start here
    main()