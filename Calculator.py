base = int(input("Enter the base number: "))
n = int(input("Enter how many powers to calculate: "))
for i in range(1, n + 1):
    result = base**i
    print(f"{base} to the power {i} is {result}")