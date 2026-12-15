x = 10
def outer ():
    y = 20
    
    def inner():
        global x
        nonlocal y
         
        x = 20 
        y = 30
    
    inner()
    print("nonlocal y =",y)
    
outer()
print("global =" ,)
