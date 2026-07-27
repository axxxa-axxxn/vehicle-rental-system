# services/rental_service.py

from models.rental import Rental


class RentalService:
    """Handles all rental operations."""

    def __init__(self):
        self.vehicles = []
        self.customers = []
        self.rentals = []
        self._next_rental_id = 1

    # -------------------------
    # Add Data
    # -------------------------

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def add_customer(self, customer):
        self.customers.append(customer)

    # -------------------------
    # Display Methods
    # -------------------------

    def show_all_vehicles(self):
        if not self.vehicles:
            print("\nNo vehicles available.")
            return

        print("\n========== ALL VEHICLES ==========")
        for vehicle in self.vehicles:
            print(vehicle)
            print("-" * 40)

    def show_available_vehicles(self):
        available = [v for v in self.vehicles if v.available]

        if not available:
            print("\nNo vehicles available for rent.")
            return

        print("\n====== AVAILABLE VEHICLES ======")
        for vehicle in available:
            print(vehicle)
            print("-" * 40)

    def show_customers(self):
        if not self.customers:
            print("\nNo customers found.")
            return

        print("\n========== CUSTOMERS ==========")
        for customer in self.customers:
            print(customer)
            print("-" * 40)

    # -------------------------
    # Search Methods
    # -------------------------

    def find_vehicle(self, vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.vehicle_id == vehicle_id:
                return vehicle
        return None

    def find_customer(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    # -------------------------
    # Rental Methods
    # -------------------------

    def rent_vehicle(self, customer_id, vehicle_id, days):

        customer = self.find_customer(customer_id)
        vehicle = self.find_vehicle(vehicle_id)

        if customer is None:
            print("\nCustomer not found.")
            return

        if vehicle is None:
            print("\nVehicle not found.")
            return

        if not vehicle.available:
            print("\nVehicle is already rented.")
            return

        vehicle.rent()
        customer.rent_vehicle(vehicle)

        rental = Rental(
            self._next_rental_id,
            customer,
            vehicle,
            days
        )

        self.rentals.append(rental)
        self._next_rental_id += 1

        print("\nRental Successful!")
        print(rental.generate_receipt())

    # -------------------------
    # Return Vehicle
    # -------------------------

    def return_vehicle(self, vehicle_id):

        vehicle = self.find_vehicle(vehicle_id)

        if vehicle is None:
            print("\nVehicle not found.")
            return

        if vehicle.available:
            print("\nVehicle is already available.")
            return

        vehicle.return_vehicle()

        for customer in self.customers:
            if vehicle in customer.rented_vehicles:
                customer.return_vehicle(vehicle)

        print("\nVehicle returned successfully!")

    # -------------------------
    # Rental History
    # -------------------------

    def show_rentals(self):

        if not self.rentals:
            print("\nNo rental history found.")
            return

        print("\n========== RENTAL HISTORY ==========")

        for rental in self.rentals:
            print(rental.generate_receipt())
            print()