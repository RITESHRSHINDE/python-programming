import threading 

balance = 0
lock = threading.Lock()
def increment():
    global balance 
    for i in range(100000):
        with lock:
            balance += 1

t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)
        
t1.start()
t2.start()

t1.join()
t2.join()

print("final balance " ,balance)