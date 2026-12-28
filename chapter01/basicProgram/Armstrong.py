n = 150

# for i in range(1,n):
temp = n
power = len(str(n))
sum = 0

while temp > 0:
        digit = temp % 10
        sum = sum + digit ** power
        temp = temp // 10

if sum == n:
    print("armstrong number")
else:
      print("not!!! armstrong number")


    
