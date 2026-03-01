num=5
sp=0
for sv in range(1,num+1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for col in range(sv,num+1):
        print(col,end=' ')
    print()
    sp+=1