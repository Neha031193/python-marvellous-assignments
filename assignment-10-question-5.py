def odd(number) : 
    for i in range(1, number + 1, 2):
        print(i)

def main():
    no = int(input("Enter No : "))
    odd(no)
    
if __name__ == "__main__" : #execution start here
    main()
