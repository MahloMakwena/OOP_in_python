#Base class
class Vehicle:
    def __init__(self, name):
        self.name=name
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

#sub classes
class Car(Vehicle):
    def move(self):
        print(f"{self.name} can be Driven")


class Plane(Vehicle):
    def move(self):
        print(f"{self.name} Flyies")


class Boat(Vehicle):
    def move(self):
        print(f"{self.name} Sails")



# A list of different vehicles
vehicles = [Car("Car"), Plane("Plane"), Boat("Boat")]

# Calling move() on each vehicle type
for vehicle in vehicles:
    vehicle.move()
