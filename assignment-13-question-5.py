def Grade(marks):
    if marks >= 75:
        print("Distinction")
    elif marks >= 60:
        print("First Class")
    elif marks >= 50:
        print("Second Class")
    else :
         print("Fail")

def main():
    print("Enter first Number : ")
    mark = float(input())
    Grade(mark)
   
if __name__ == "__main__" : #execution start here
    main()