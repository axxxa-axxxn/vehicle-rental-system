# models/car.py

from models.vehicle import Vehicle


class Car(Vehicle):
    """Represents a car available for rent."""

    def __init__(self, vehicle_id, brand, model, rent_per_day, fuel_type, doors):
        super().__init__(vehicle_id, brand, model, rent_per_day)
        self._fuel_type = fuel_type
        self._doors = doors

    # -------------------------
    # Properties
    # -------------------------

    @property
    def fuel_type(self):
        return self._fuel_type

    @property
    def doors(self):
        return self._doors

    # -------------------------
    # Magic Methods
    # -------------------------

    def __str__(self):
        status = "Available" if self.available else "Rented"

        return (
            f"[{self.vehicle_id}] Car\n"
            f"Brand      : {self.brand}\n"
            f"Model      : {self.model}\n"
            f"Fuel Type  : {self.fuel_type}\n"
            f"Doors      : {self.doors}\n"
            f"Rent/Day   : Rs.{self.rent_per_day}\n"
            f"Status     : {status}"
        )

    def __repr__(self):
        return (
            f"Car("
            f"id={self.vehicle_id}, "
            f"brand='{self.brand}', "
            f"model='{self.model}', "
            f"fuel='{self.fuel_type}')"
        )