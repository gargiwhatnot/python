#creating function
# == to check if two values are same
def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3: #there can be strings, numbers, booleans, floats
        return num1
    elif num2 > num1 and num2 >= num3:
        return num2
    else:
        return num3

print(max_num(2,3,4))
#function calling to get output