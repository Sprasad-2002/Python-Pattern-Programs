num=5
space=0
for sv in range(1,num+1):
    for sp in range(1,space+1):
        print(' ',end=' ')
    for col in range(sv,num+1):
        print(col,end=' ')
    print()
    space+=1