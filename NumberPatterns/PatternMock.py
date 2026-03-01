num=4
val=1
for row in range(1,num+1):
    for col in range(1,row+1):
        print(val,end=" ")
        val+=1
    print()