                      #Secrete Code Languege
#coding
import random
import string
while True:
    user=input("Enter the text: ")
    option=int(input("Enter the option '0' for encode and '1' decode: "))

    random_string = ""
    character_pool = string.ascii_letters
    random_unique_letters = random.sample(character_pool, k=3)
    random_char="".join(random_unique_letters)
    random_unique_letters2 = random.sample(character_pool, k=3)
    random_char2="".join(random_unique_letters2)
    try:
        lenuser=int(len(user))
        if lenuser>=3:
            if option==0:
                newword=user[1:]+user[0]
                newword=random_char+newword+random_char2
                print(f"Encoded:{newword}")
            elif option==1:
                trimmed = user[3:-3]
                newword = trimmed[-1] + trimmed[:-1]
                print(f"Decoded:{newword}")
            else:
                print("Invalid option")    
        else:
            print(user[-1:1])
    except:
        print("This can't be decoded.")