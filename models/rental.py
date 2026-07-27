# models/rental.py

from datetime import datetime


class Rental:
    """Represents a vehicle rental."""

    def __init__(self, rental_id, customer, vehicle, days):
        self._rental_id = rental_id
        self._customer = customer
        self._vehicle = vehicle
        self._days = days
        self._rental_date = datetime.now()
        self._total_cost = vehicle.calculate_cost(days)

    # -------------------------
    # Properties
    # -------------------------

    @property
    def rental_id(self):
        return self._rental_id

    @property
    def customer(self):
        return self._customer

    @property
    def vehicle(self):
        return self._vehicle

    @property
    def days(self):
        return self._days

    @property
    def rental_date(self):
        return self._rental_date

    @property
    def total_cost(self):
        return self._total_cost

    # -------------------------
    # Methods
    # -------------------------

    def generate_receipt(self):
        """Returns a formatted rental receipt."""
        return (
            "\n========== RENTAL RECEIPT ==========\n"
            f"Rental ID   : {self.rental_id}\n"
            f"Customer    : {self.customer.name}\n"
            f"Vehicle     : {self.vehicle.brand} {self.vehicle.model}\n"
            f"Days        : {self.days}\n"
            f"Rent/Day    : Rs.{self.vehicle.rent_per_day}\n"
            f"Total Cost  : Rs.{self.total_cost}\n"
            f"Date        : {self.rental_date.strftime('%d-%m-%Y %H:%M')}\n"
            "===================================="
        )

    # -------------------------
    # Magic Methods
    # -------------------------

    def __str__(self):
        return (
            f"Rental #{self.rental_id} | "
            f"{self.customer.name} -> "
            f"{self.vehicle.brand} {self.vehicle.model}"
        )

    def __repr__(self):
        return (
            f"Rental("
            f"id={self.rental_id}, "
            f"customer='{self.customer.name}', "
            f"vehicle='{self.vehicle.brand} {self.vehicle.model}')"
        )