num=5
sp=num-1
for sv in range(num,0,-1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for col in range(sv,num+1):
        print(col,end=' ')
    print()
    sp-=1