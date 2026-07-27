# models/bike.py

from models.vehicle import Vehicle


class Bike(Vehicle):
    """Represents a bike available for rent."""

    def __init__(self, vehicle_id, brand, model, rent_per_day, engine_cc, bike_type):
        super().__init__(vehicle_id, brand, model, rent_per_day)
        self._engine_cc = engine_cc
        self._bike_type = bike_type

    # -------------------------
    # Properties
    # -------------------------

    @property
    def engine_cc(self):
        return self._engine_cc

    @property
    def bike_type(self):
        return self._bike_type

    # -------------------------
    # Magic Methods
    # -------------------------

    def __str__(self):
        status = "Available" if self.available else "Rented"

        return (
            f"[{self.vehicle_id}] Bike\n"
            f"Brand      : {self.brand}\n"
            f"Model      : {self.model}\n"
            f"Engine     : {self.engine_cc}cc\n"
            f"Type       : {self.bike_type}\n"
            f"Rent/Day   : Rs.{self.rent_per_day}\n"
            f"Status     : {status}"
        )

    def __repr__(self):
        return (
            f"Bike("
            f"id={self.vehicle_id}, "
            f"brand='{self.brand}', "
            f"model='{self.model}', "
            f"engine_cc={self.engine_cc})"
        )