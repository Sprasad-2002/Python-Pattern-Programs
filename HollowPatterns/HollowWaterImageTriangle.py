num=5
stars=num
for row in range(1,num+1):
    for col in range(1,stars+1):
        if row==1 or col==1 or row+col==num+1:
            print("*",end=" ")
        else:
            print(" ",end=" ")  
    print()
    stars-=1
    