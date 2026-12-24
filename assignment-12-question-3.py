Add = lambda No1,No2 :  No1 + No2

Sub = lambda No1,No2 :  No1 - No2

Mul = lambda No1,No2 :  No1 * No2

Div = lambda No1,No2 :  No1 / No2

def main():
    print("Enter first Number : ")
    No1 = int(input())

    print("Enter second Number : ")
    No2 = int(input())
    
    AddResult = Add(No1,No2)
    print("Addition is : ", AddResult)
    SubResult = Sub(No1,No2)
    print("Subtraction is : ", SubResult)
    MulResult = Mul(No1,No2)
    print("Multiplication is : ", MulResult)
    DivResult = Div(No1,No2)
    print("Division is : ", DivResult)
   
if __name__ == "__main__" : #execution start here
    main()