AreaRectangle = lambda No1,No2 :  No1 * No2

def main():
    print("Enter length : ")
    len = int(input())

    print("Enter width : ")
    wid = int(input())

    result = AreaRectangle(len,wid)
    print("area of rectangle is : ", result)
    
   
if __name__ == "__main__" : #execution start here
    main()