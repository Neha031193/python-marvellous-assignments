def VowelConsonant(char):
    if char in "aeiouAEIOU":
        return True
    else:
        return False

def main():
    character = input("Enter a character : ")
    result = VowelConsonant(character)
  
    if(result == True):
        print("Vowel")
    else :
        print("Consonant") 
   
if __name__ == "__main__" : #execution start here
    main()