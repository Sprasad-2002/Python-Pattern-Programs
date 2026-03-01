num=5
sp=0
for ev in range(num+1,1,-1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for col in range(1,ev):
        print(col,end=' ')
    print()
    sp+=1