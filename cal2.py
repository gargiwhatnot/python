num1 = float(input("Enter a num1: "))
op = input("Enter a operator: ")
num2 = float(input("Enter a num2: "))

if op == "+":
    result = num1 + num2
elif op == "-":
    result = num1 - num2
elif op == "*":
    result = num1 * num2
elif op == "%":
    result = num1 % num2
else:
    print("Operation not supported")

print(result)
