class Vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name = name
        self.maxspeed = maxspeed
        self.mileage  = mileage
class bus(Vehicle):
    pass
bus = bus("Volvo",180,12)
print("Vehicle name is",bus.name,"speed:",bus.maxspeed,"mileage:",bus.mileage)