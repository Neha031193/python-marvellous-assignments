def perfectNo(number):
    total = 0
    for i in range(1, number):
        if number % i == 0:
            total = total + i

    return total

def main():
    no = int(input("Enter No : "))
    result = perfectNo(no)
  
    if(no > 0 and result == no):
        print("Perfect Number")
    else :
        print("Not Perfect Number") 
   
if __name__ == "__main__" : #execution start here
    main()
