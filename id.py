class person( object):
    def __init__(self,name,idno):
        self.name = name
        self.idno = idno
    def display(self):
        print("name:",self.name)
        print("idno:",self.idno)

class employee(person):
    def __init__(self, name, idno, salary,post):
        self.salary = salary
        self.post = post
        person.__init__(self, name, idno)
a = employee("rahul", 102030405, 20, "intern")
a.display()
