N = int(input("Enter the number for Square of N natural number from 1 : "))
count=0
for i in range(1, N+1):
    count+=i**2
print(count)