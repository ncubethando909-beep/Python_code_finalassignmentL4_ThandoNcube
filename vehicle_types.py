from base_model import Vehicle

class Car(Vehicle):
    def calculate_bill(self, days): return (self._daily_rate * days) + 10

class Motorcycle(Vehicle):
    def calculate_bill(self, days): return self._daily_rate * days

class Truck(Vehicle):
    def calculate_bill(self, days): return (self._daily_rate * days) + 50

class Van(Vehicle):
    def calculate_bill(self, days): return (self._daily_rate * days) + 25

class ElectricCar(Vehicle):
    def calculate_bill(self, days): return (self._daily_rate * days) - 5