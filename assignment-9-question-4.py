square = lambda val : (val * val * val)  

def main():
    no = int(input("Enter No : "))
    result = square(no)
  
    print("Cube is : ", result)
   
if __name__ == "__main__" : #execution start here
    main()
