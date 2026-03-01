num=5
spaces=0
val=num
for row in range(1,num+1):
    for sp in range(1,spaces+1):
        print(' ',end=' ')
    for col in range(1,val+1):
        print(col,end=' ')
    print()
    if row<num//2+1:
        spaces+=1
        val-=2
    else:
        spaces-=1
        val+=2