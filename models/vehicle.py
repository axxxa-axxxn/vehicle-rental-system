# models/vehicle.py

class Vehicle:
    """Parent class for all vehicles."""

    def __init__(self, vehicle_id, brand, model, rent_per_day):
        self._vehicle_id = vehicle_id
        self._brand = brand
        self._model = model
        self._rent_per_day = rent_per_day
        self._available = True

    # -------------------------
    # Properties (Encapsulation)
    # -------------------------

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @property
    def brand(self):
        return self._brand

    @property
    def model(self):
        return self._model

    @property
    def rent_per_day(self):
        return self._rent_per_day

    @property
    def available(self):
        return self._available

    # -------------------------
    # Methods
    # -------------------------

    def rent(self):
        """Rent the vehicle if available."""
        if self._available:
            self._available = False
            return True
        return False

    def return_vehicle(self):
        """Return the rented vehicle."""
        self._available = True

    def calculate_cost(self, days):
        return self._rent_per_day * days

    # -------------------------
    # Magic Methods
    # -------------------------

    def __str__(self):
        status = "Available" if self._available else "Rented"
        return (
            f"[{self._vehicle_id}] "
            f"{self._brand} {self._model} | "
            f"Rs.{self._rent_per_day}/day | {status}"
        )

    def __repr__(self):
        return (
            f"Vehicle("
            f"id={self._vehicle_id}, "
            f"brand='{self._brand}', "
            f"model='{self._model}')"
        )