num=5
space=0
stars=num
for row in range(1,num+1):
    for sp in range(1,space+1):
        print(' ',end=' ')
    for col in range(1,stars+1):
        if col==1 or col==stars or row==1 or row==num:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    space+=1    
    stars-=1    