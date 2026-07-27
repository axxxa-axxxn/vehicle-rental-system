# models/customer.py

class Customer:
    """Represents a customer."""

    def __init__(self, customer_id, name, phone):
        self._customer_id = customer_id
        self._name = name
        self._phone = phone
        self._rented_vehicles = []

    # -------------------------
    # Properties
    # -------------------------

    @property
    def customer_id(self):
        return self._customer_id

    @property
    def name(self):
        return self._name

    @property
    def phone(self):
        return self._phone

    @property
    def rented_vehicles(self):
        return self._rented_vehicles

    # -------------------------
    # Methods
    # -------------------------

    def rent_vehicle(self, vehicle):
        """Add a rented vehicle to the customer's record."""
        self._rented_vehicles.append(vehicle)

    def return_vehicle(self, vehicle):
        """Remove a returned vehicle from the customer's record."""
        if vehicle in self._rented_vehicles:
            self._rented_vehicles.remove(vehicle)

    # -------------------------
    # Magic Methods
    # -------------------------

    def __str__(self):
        return (
            f"Customer ID : {self.customer_id}\n"
            f"Name        : {self.name}\n"
            f"Phone       : {self.phone}\n"
            f"Vehicles    : {len(self.rented_vehicles)}"
        )

    def __repr__(self):
        return (
            f"Customer("
            f"id={self.customer_id}, "
            f"name='{self.name}')"
        )