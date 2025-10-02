from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def calculate_cost(self, total_hours: int):
        pass


class BikePayment(Payment):
    def __init__(self):
        self.hourly_cost = 2

    def calculate_cost(self, total_hours):
        return self.hourly_cost * total_hours
    
class TruckPayment(Payment):
    def __init__(self):
        self.hourly_cost = 6

    def calculate_cost(self, total_hours):
        return self.hourly_cost * total_hours
    

class CarPayment(Payment):
    def __init__(self):
        self.hourly_cost = 4

    def calculate_cost(self, total_hours):
        return self.hourly_cost * total_hours
