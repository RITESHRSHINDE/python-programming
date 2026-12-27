def my_fun(fun):
    def wraper():
        print("-----before decorator call----")
        fun()
        print("-----after decorator call------")
    return wraper
@my_fun
def greet():
    print("hello world")

greet()