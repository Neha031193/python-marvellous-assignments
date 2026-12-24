AreaCircle = lambda rad :  rad * rad * 3.14159

def main():
    print("Enter raduis : ")
    raduis = float(input())

    result = AreaCircle(raduis)
    print("area of circle is : ", result)
    
   
if __name__ == "__main__" : #execution start here
    main()