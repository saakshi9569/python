# diamond pattern
#         * 
#       * * * 
#     * * * * * 
#   * * * * * * * 
# * * * * * * * * * 
#   * * * * * * * 
#     * * * * * 
#       * * * 
#         * 

n=int(input("Enter the number: "))
# upper surface
for i in range(1,n+1):
    for space in range(n-i):
        print(" ", end=" ")
    for j in range(1,2*i):
        print("*",end=" ")
    print()
# lower surface
for i in range(n-1,0,-1):
    for space in range(n-i):
        print(" ", end=" ")
    for j in range(1,2*i):
        print("*", end=" ")
    print()
