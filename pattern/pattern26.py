# * 
# * * 
# * * * 
# * * * * 
# * * * * * 
# * * * * 
# * * *   
# * *     
# * 

n=int(input("Enter the number:"))
# upper surface
for i in range(1,n+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
# lower surface
for i in range(n-1,0,-1):
    for j in range(1,i+1):
        print("*", end=" ")
    for j in range(n-i-1):
        print(" ",end=" ")
    print()