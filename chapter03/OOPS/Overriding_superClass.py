class group:
    def friends(self):
        print("hiiiiiiiii")

class family(group):
    def friends(self):
        super().friends()# by using super() keyword can use parent class behaviour  
        print("hello")
me = family()
me.friends()