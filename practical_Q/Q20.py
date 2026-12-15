import threading

def task():
    for i in range(1, 5):
        print("Task:", i)

t = threading.Thread(target=task)

t.start()
t.join()

print("Task Completed")