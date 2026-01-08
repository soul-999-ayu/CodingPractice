symbol = input("Enter a symbol: ")
n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print((symbol + " ") * i)

for i in range(n - 1, 0, -1):
    print(" " * (n - i), end="")
    print((symbol + " ") * i)