num=5
stars=num
space=0
for row in range(1,num+1):
    for sp in range(1,space+1):
        print(" ",end=" ")
    for col in range(1,stars+1):
        if row==1 or row==num or col==stars or col==1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    if row<num//2+1:
        stars-=2
        space+=1
    else:
        stars+=2
        space-=1
