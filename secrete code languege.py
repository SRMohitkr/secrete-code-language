                      #Secrete Code Languege
#coding

user=input("Type that you want to send: ")
letters=list(user)
i=0
for i in range(len(user)):
    i=i+1
if(i==3 or i>3):
    char=letters.pop()
    letters.insert(0, char)
    letters="".join(letters)
    alpha={"a","b","c","d","e","f","g"}
    reversedtext=letters[::-1]
    print(reversedtext)

    