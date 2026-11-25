# pascal triangle
#            1
#          1   1
#        1   2   1
#      1   3   3    1
#    1  4    6   4   1
#  1  5   10   10  5   1

rows=int(input("Enter the rows: "))
coeff=1
for i in range(1, rows+1):
    for space in range(1, rows-i+1):
        print(" ", end="  ")
    for j in range(0,i):
        if j==0 or i==0:
            coeff=1
        else:
            coeff=coeff* (i-j)//j
        print(coeff, end = "  ")
    print()

# For example, 
# when i = 5:
# j	    Calculation	   Coefficient
# 0	    Initial value	1
# 1	    1 × 4 / 1	    4
# 2	    4 × 3 / 2	    6
# 3	    6 × 2 / 3	    4
# 4	    4 × 1 / 4	    1