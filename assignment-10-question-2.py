def sum(number) : 
    total = 0 
    for i in range(1, number + 1):
        total = total + i
    return total

def main():
    no = int(input("Enter No : "))
    result = sum(no)
    print("Sum is : ",result)
  
   
if __name__ == "__main__" : #execution start here
    main()
