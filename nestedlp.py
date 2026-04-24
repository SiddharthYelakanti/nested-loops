string = input("Enter your own word:  ") #input of word

char = input("Enter a character:  ") #input of character
 
i = 0
count = 0
while ( i < len(string)):
    if (string[i] == char):
        count = count + 1
    i = i + 1

print("The total number of times ", char , "has Occured = " , count)    
