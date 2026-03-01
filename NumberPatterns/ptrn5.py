num=5
sp=num-1
for ev in range(1,num+1):
    for sp in range(1,sp+1):
        print(' ',end=' ')
    for col in range(ev,0,-1):
        print(col,end=' ')
    print()
    sp-=1