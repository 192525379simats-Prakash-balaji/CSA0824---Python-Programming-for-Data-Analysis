"""
n = int(input("Enter the number for sum of N factorial"))

sum_factorials = 0

for i in range(1, n + 1):
    factorial = 1

    for j in range(1, i + 1):
        factorial *= j

    sum_factorials += factorial

print(f'The sum of factorials from 1 to {n} is {sum_factorials}')
"""


import sys

sys.set_int_max_str_digits(10000000)

n = int(input("Enter the number for sum of N factorial: "))

sum_factorials = 0
factorial = 1

for i in range(1, n + 1):
    if i > 1:
        factorial *= i
    sum_factorials += factorial

print(f'The sum of factorials from 1 to {n} is {sum_factorials}')
