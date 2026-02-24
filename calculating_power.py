count = int(input("How many power calculations do you want to do? "))

for i in range(count):
    base = float(input("\nEnter the base number: "))
    exponent = float(input("Enter the exponent: "))
    
    result = base ** exponent
    print("Result:", result)