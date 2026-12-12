#write a python code to iterate the first n numbers and each
#iteration, print the sum of the current and previous number


n = int(input('enter the number:  '))
prev = 0
for i in range (1,n+1):
    prev = i - 1
    res = prev + i
    print(i)
    
    print("the sum is ",res)