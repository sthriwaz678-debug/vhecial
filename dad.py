class dad:
    def __init__(self,eyes,aggressive):
        self.eyes = eyes
        self.aggressive = aggressive
    def display(self):
        print("eyes:",self.eyes)
        print("aggressive:",self.aggressive)
class son(dad):
    def __init__(self,name,age,eyes,aggressive):
        self.name = name
        self.age = age
        dad.__init__(self,eyes,aggressive)
obj = son ("penguin", 5, "black", True)
obj.display()
    