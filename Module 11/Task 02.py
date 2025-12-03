class Vehicle:
    def __init__(self, plate_id, top_speed):
        self.plate_id = plate_id
        self.top_speed = top_speed
        self.odometer = 0

    def travel(self, duration_hours, speed_kmh):
        actual_speed = min(speed_kmh, self.top_speed)
        self.odometer += actual_speed * duration_hours

class ElectricVehicle(Vehicle):
    def __init__(self, plate_id, top_speed, battery_kwh):
        super().__init__(plate_id, top_speed)
        self.battery_kwh = battery_kwh

class FuelVehicle(Vehicle):
    def __init__(self, plate_id, top_speed, fuel_liters):
        super().__init__(plate_id, top_speed)
        self.fuel_liters = fuel_liters

ev = ElectricVehicle("ABC-15", 180, 52.5)
fv = FuelVehicle("ACD-123", 165, 32.3)

ev.travel(3, 180)
fv.travel(3, 165)

print(f"Electric vehicle km: {ev.odometer}")
print(f"Fuel vehicle km: {fv.odometer}")
