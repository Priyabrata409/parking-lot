from abc import ABC, abstractmethod
from payment import Payment, BikePayment, CarPayment, TruckPayment
import time

class Vehicle(ABC):
    def __init__(self, number_plate):
        self.number_plate = number_plate
        self.current_time = time.time()
        self.payment_object:Payment = None

    def calculate_total_time(self):
        return time.time()-self.current_time // 3600
    
    def calculate_total_amount(self):
        total_hours = self.calculate_total_time()
        return self.payment_object.calculate_cost(total_hours)
    


class Bike(Vehicle):
    def __init__(self, number_plate):
        super().__init__(number_plate)
        self.payment_object = BikePayment()



class Truck(Vehicle):
    def __init__(self, number_plate):
        super().__init__(number_plate)
        self.payment_object = TruckPayment()



class Car(Vehicle):
    def __init__(self, number_plate):
        super().__init__(number_plate)
        self.payment_object = CarPayment()
    

class VehicleFactory:
    @staticmethod
    def get_vehicle(vehicle_type: str, number_plate: str) -> Vehicle:
        if vehicle_type == "Bike":
            return Bike(number_plate)
        if vehicle_type == "Truck":
            return Truck(number_plate)
        if vehicle_type == "Car":
            return Car(number_plate)
    