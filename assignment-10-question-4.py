def even(number) : 
    for i in range(2, number + 1, 2):
        print(i)

def main():
    no = int(input("Enter No : "))
    even(no)
    
if __name__ == "__main__" : #execution start here
    main()
