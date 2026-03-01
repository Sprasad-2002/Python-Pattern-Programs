num=4
space=num-1
stars=1
for row in range(1,num+1):
    for sp in range(1,space+1):
        print(" ",end=" ")
    for col in range(1,stars+1):
        if col==1 or row==num or col==stars:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    space-=1        
    stars+=2