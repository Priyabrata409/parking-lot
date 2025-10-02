from vehicle import Vehicle

class BillingService:
    def vehicle_bill(self, vehicle: Vehicle):
        return vehicle.calculate_total_amount()