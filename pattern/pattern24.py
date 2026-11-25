# * * * * * 
# * * * *   
# * * *     
# * *       
# *       

n=int(input("Enter the number: "))
for i in range(n,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    for space in range(n-i):
        print(" ", end=" ")
    print()