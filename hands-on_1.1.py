string=input("Enter the String:")
sub_string=input("Enter subString:")
count=0
n=len(string)
m=len(sub_string)
for i in range(n):
    if string[i:i+m]==sub_string:
        count+=1
print(count) 