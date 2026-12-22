divisible = lambda val : (val % 3 == 0) & (val % 5 == 0)

def main():
    no = int(input("Enter No : "))
    result = divisible(no)
  
    if(result):
        print("Number is divisibe by 3 and 5")
    else :
        print("Number is not divisibe by 3 and 5") 
   
if __name__ == "__main__" : #execution start here
    main()
