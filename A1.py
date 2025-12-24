class Vehicle:
    def __init__(self, name, seating_capacity, fare_per_person):
        self.name = name
        self.seating_capacity = seating_capacity
        self.fare_per_person = fare_per_person

    def calculate_fare(self):
        return self.seating_capacity * self.fare_per_person

class Bus(Vehicle):
    def calculate_fare(self):
        base_fare = super().calculate_fare()
        maintenance_charge = base_fare * 0.10
        total_fare = base_fare + maintenance_charge
        return total_fare

bus = Bus("School Bus", 50, 20)
print("Total Bus Fare:", bus.calculate_fare())