# def chkGreater(val1 , val2):
#     if(val1 > val2):
#        print("No1 is greater")
#     else :
#        print("No2 is greater") 

chkGreater = lambda val1,val2 : (val1 > val2)  

def main():
    no1 = int(input("Enter No1 : "))
    no2 = int(input("Enter No2 : "))
    result = chkGreater(no1,no2)
    if(result):
        print("No1 is greater")
    else :
        print("No2 is greater") 
   
if __name__ == "__main__" : #execution start here
    main()
