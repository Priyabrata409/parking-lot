from vehicle import Vehicle
from parking_strategy import ParkingStrategy

class ParkingLot:
    def __init__(self, floors: int, rows: int, columns: int, parking_strategy: ParkingStrategy):
        self.parking_space  = [[[0 for _ in range(columns)] for _ in range(rows)] for floor in range(floors)]
        self.vehicle_location_map = {}
        self.parking_stategy = parking_strategy


    def park(self, vehicle: Vehicle):
        floor,row, col = self.parking_stategy.allocate(self.parking_space)
        self.parking_space[floor][row][col] = 1
        self.vehicle_location_map[vehicle] = [floor, row, col]

    
    def leave(self, vehicle: Vehicle):
        if vehicle not in self.vehicle_location_map:
            print("Vehicle not in parking. Please contact admin")
            return

        location = self.vehicle_location_map.pop(vehicle)
        self.parking_space[location[0]][location[1]][location[2]] = 0




