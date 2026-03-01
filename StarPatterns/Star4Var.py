num=5
space=num-1
for row in range(1,num+1):
    for sp in range(space):
        print(" ",end=" ")
    for col in range(1,row+1):
        print("*",end=" ")
    space-=1      
    print()