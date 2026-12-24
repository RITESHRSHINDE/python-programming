import threading,time
n = int(input("enter a number :  "))

def task1():
    for i in range(n):
        square = i*i
        print(square)

def task2():
    time.sleep(0.1)
    for i in range(n):
        cube = i*i*i
        print(cube)

thread1 = threading.Thread(target=task1)
thread2 = threading.Thread(target=task2)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("squares & cubes of given number")

