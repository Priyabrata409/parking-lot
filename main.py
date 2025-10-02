from parkinglot import ParkingLot
from vehicle import Car, Truck, Bike
from parking_strategy import NextAvailableStrategy


def main():
    parking_strategy = NextAvailableStrategy()
    parkinglot = ParkingLot(2,3,4, parking_strategy)
    bike1 = Bike("AHSB5431")
    bike2 = Bike("NSGH5432")
    car1 = Car("POSH9821")
    truck1 = Truck("JAKI6523")
    parkinglot.park(bike1)
    parkinglot.park(bike2)
    parkinglot.park(truck1)
    parkinglot.park(car1)

    parkinglot.leave(bike1)
    parkinglot.leave(bike2)
    parkinglot.leave(car1)
    parkinglot.leave(truck1)

    print(bike1.calculate_total_amount())
    print(bike2.calculate_total_amount())
    
main()

    
