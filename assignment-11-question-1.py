def prime(number):
    count = 0
    for i in range(1, number + 1):
        if number % i == 0:
            count = count + 1

    return count

def main():
    no = int(input("Enter No : "))
    result = prime(no)
  
    if(result == 2):
        print("Prime Number")
    else :
        print("Not Prime") 
   
if __name__ == "__main__" : #execution start here
    main()
