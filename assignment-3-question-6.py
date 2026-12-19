import sys

def getDetails(value):
    print("Data Type: ", type(value))
    print("Memory Address: ", id(value))
    print("Size in Bytes: ", sys.getsizeof(value))

def main():

   userInput = input("Enter Value: ")
   getDetails(userInput)

   
if __name__ == "__main__" : #execution start here
    main()