num = 5

for row in range(1, num + 1):

    
    for space in range(num - row):
        print(" ", end=" ")

    # numbers
    for col in range(row):
        print(num - col, end=" ")

    print()
