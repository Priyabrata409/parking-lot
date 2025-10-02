from abc import ABC, abstractmethod

class ParkingStrategy(ABC):
    def allocate(self, parking_space: str):
        pass

class NextAvailableStrategy(ParkingStrategy):
    def allocate(self, parking_space):
        for floor in range (len(parking_space)):
            for row in range(len(parking_space[0])):
                for col in range(len(parking_space[0][0])):
                    if parking_space[floor][row][col] == 0:
                        return [floor, row, col]
        return None
