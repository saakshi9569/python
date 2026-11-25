#             *  
#          *  *  *  
#       *  *  *  *  *  
#    *  *  *  *  *  *  *  
# *  *  *  *  *  *  *  *  * 

n=int(input("Enter the numbers: "))
for i in range(1,n+1):
    for space in range(n-i):
        print("  ", end=" ")
    for j in range(1,2*i):
        print("* ", end=" ")
    print()
