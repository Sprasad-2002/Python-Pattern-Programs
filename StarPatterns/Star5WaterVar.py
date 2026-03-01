num=4
space=0
stars=num*2-1
for row in range(1,num+1):
    for sp in range(1,space+1):
        print(" ",end=" ")  
    for col in range(1,stars+1):
        print("*",end=" ")
    print()
    space+=1
    stars-=2