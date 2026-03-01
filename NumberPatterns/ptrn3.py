num=4
space=num//2+1
val=1
for row in range(1,num+1):
    for sp in range(1,space+1):
        print(' ',end=' ')
    for col in range(1,val+1):
        print(col,end=' ')
    print()
    space-=1
    val+=2