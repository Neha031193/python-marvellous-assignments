def multiplication(number) : 
    for  i in range(number, 11):
        print(" ",number * i)

def main():
    no = int(input("Enter No : "))
    multiplication(no)
  
   
if __name__ == "__main__" : #execution start here
    main()
