class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print(f"{self.make} {self.model} has started engine")


class Car(Vehicle):
    def __init__(self, make, model, year, car_type):
        super().__init__(make, model, year)
        self.car_type = car_type
    
    def accelerate(self):
        print(f"{self.make} {self.model} can accelerate")



class Truck(Vehicle):
    def __init__(self, make, model, year, truck_type):
        super().__init__(make, model, year)
        self.truck_type = truck_type

    def load(self):
        print(f"{self.make}{self.model} can load")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, motorcycle_type):
        super().__init__(make, model, year)
        self.motorcycle_type = motorcycle_type

    def wheelie(self):
        print(f"{self.make}{self.model} can wheelie")


car1 = Car("toyota","corolla","2020","sedan")
truck1 = Truck("Mazda","titan","1990","loader")
bike1 = Motorcycle("Kawasaki","GTO","1996","Sport")

car1.start_engine()
truck1.start_engine()
bike1.start_engine()



print(car1.car_type)
print(car1.accelerate())
print(truck1.truck_type)
print(truck1.load())
print(bike1.motorcycle_type)
print(bike1.wheelie())