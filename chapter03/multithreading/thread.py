import threading, time

def brew(drink):
    time.sleep(2)
    print(f"ready: {drink}")

n = input("enter a drink")
n1 = input("enter a drink")

threads = [threading.Thread(target=brew, args=(d,)) for d in (n,n1)]
for t in threads: t.start()
for t in threads: t.join()
print("breakfast searved !!")