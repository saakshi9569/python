# A 
# B B 
# C C C 
# D D D D 
# E E E E E 

rows=int(input("Enter the no of rows:"))
ascii_value = 65
for i in range(1, rows+1):
    for j in range(1, i+1):
        temp=chr(ascii_value)
        print(temp, end=" ")
    ascii_value +=1
    print()