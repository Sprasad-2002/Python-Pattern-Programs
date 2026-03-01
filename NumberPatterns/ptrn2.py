num=5
space=num//2
val=1
for  row in range(1,num+1):
    for space in range(1,space+1):
        print(' ',end=' ')
    for col in range(1,val+1):
        print(col,end=' ')
    print()
    if row<num//2+1:
        space-=1
        val+=2
    else:
        space+=1
        val-=2