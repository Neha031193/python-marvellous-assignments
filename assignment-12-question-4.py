def Display(number):
    for i in range(1, number + 1):
        print(i, " ")

def main():
    no = int(input("Enter No : "))
    Display(no)
  
   
if __name__ == "__main__" : #execution start here
    main()