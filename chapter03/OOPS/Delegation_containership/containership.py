# containership in python is the feature or a concept of a oop which allows a one class 
# to have object of another class as it`s data member

class engine:
    def start_engine(self):
        print("engine starting......")


class car:
    def __init__(self):
        self.start = engine()

    def start_car(self):
        self.start.start_engine()
        print("car start")

c = car()
c.start_car()
