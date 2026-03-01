num=4
for row in range(1,num+1):
    for space in range(num-row):
        print(" ",end=" ")
    for col in range(row*2-1):
        print("*",end=" ")          
    print()