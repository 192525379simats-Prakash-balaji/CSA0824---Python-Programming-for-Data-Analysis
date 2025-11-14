num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the first number: "))

a = num1
b = num2

while b != 0:
    a= b
    b =  a%b

gcd_result = a

lcm_result = (num1 * num2) // gcd_result

print(f'GCD of {num1} and {num2} is {gcd_result}')
print(f'LCM of {num1} and {num2} is {lcm_result}')
