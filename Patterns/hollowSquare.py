symbol = input("Enter a symbol: ")
n = int(input("Enter number of rows: "))

for i in range(n):
    for j in range(n):
        if i ==0 or i ==n-1 or j ==0 or j == n-1:
            print(symbol, end=" ")
        else:
            print(" ", end=" ")
    print()