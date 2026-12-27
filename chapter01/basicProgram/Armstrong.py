n = 1000

for i in range(1,n):
    temp = i
    power = len(str(i))
    sum = 0

    while temp > 0:
        digit = temp % 10
        sum = sum + digit ** power
        temp = temp // 10

    if sum == i:
        print(i)


    
