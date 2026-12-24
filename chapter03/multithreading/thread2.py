import threading,time

counter =0
lock = threading.Semaphore()

def increament():
    global counter

    for _ in range(10):
        with lock:
            counter += 1
            print(counter)


t1 = threading.Thread(target=increament)
t2 = threading.Thread(target=increament)

t1.start()
t2.start()

t1.join()
t2.join()

print(f"final count : {counter}")