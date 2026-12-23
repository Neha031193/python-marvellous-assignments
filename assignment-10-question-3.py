def fractional(number) : 
    fact = 1
    for i in range(1, number + 1):
        fact = fact * i
    return fact

def main():
    no = int(input("Enter No : "))
    result = fractional(no)
    print("fraction is : ",result)
  
   
if __name__ == "__main__" : #execution start here
    main()
