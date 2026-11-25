# S  S  S  S  S  
# S  S  S  S  S  
# S  S  O  S  S  
# S  S  S  S  S  
# S  S  S  S  S  
n=int(input("Enter the rows: "))
for i in range(1, n+1):
    for j in range(1, n+1):
        if i==(n+1)//2 and j==(n+1)//2:
            print("O ", end=" ")
        else:
            print("S ",end=" ")
    print()