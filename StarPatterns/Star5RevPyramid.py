num=4
for row in range(1,num+1):
    for space in range(1,row):
        print(" ",end=" ")  
    for col in range((num-row+1)*2-1):
        print("*",end=" ")      
    print()