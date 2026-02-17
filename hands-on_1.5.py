string=input("Enter the sentence:")
abbreviation=["AI","ML","NASA"]
result=[]
str=string.split()
for word in str:
    if word.upper() in abbreviation:
        result.append(word.upper())
    else:
        result.append(word.capitalize())
print(" ".join(result))
     
        
