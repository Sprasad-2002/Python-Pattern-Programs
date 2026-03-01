num=5
stars=1
space=num//2
for row in range(1,num+1):
    for space in range(1,space+1):
        print(" ",end=" ")
    for col in range(1,stars+1):
        print("*",end=" ")
    print()
    if row<num//2+1:
        stars+=2
        space-=1
    else:
        stars-=2
        space+=1
    